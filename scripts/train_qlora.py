"""Affinage QLoRA de Qwen3-4B-Instruct-2507 comme correcteur (Unsloth, Kaggle 1× T4).

Données : UNIQUEMENT data/final/train.jsonl (entraînement) et data/final/val.jsonl (suivi de la perte).
Le jeu de test n'est jamais lu ici.
Perte calculée uniquement sur la réponse du correcteur (train_on_responses_only), pas sur le prompt.

Sorties (dans --out) : adaptateur LoRA final (lora_correcteur/), points de contrôle, historique train_log.json.

Usage (Kaggle) : python train_qlora.py --root /kaggle/input/.../correcteur-data --out /kaggle/working
Options : --max-steps 30 (essai rapide), --epochs 1, --n-val 300
"""
import argparse
import json
import pathlib
import random
import time

MODELE = "unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit"


def charger(chemin, n=None, graine=0):
    rows = [json.loads(l) for l in open(chemin, encoding="utf-8")]
    if n:
        random.Random(graine).shuffle(rows)
        rows = rows[:n]
    return [{"messages": r["messages"]} for r in rows]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--epochs", type=float, default=1.0)
    ap.add_argument("--max-steps", type=int, default=-1)
    ap.add_argument("--n-val", type=int, default=300, help="exemples de val pour la perte de validation")
    ap.add_argument("--lr", type=float, default=2e-4)
    ap.add_argument("--rang", type=int, default=16)
    a = ap.parse_args()
    root, out = pathlib.Path(a.root), pathlib.Path(a.out)

    from unsloth import FastLanguageModel  # importer unsloth avant transformers/trl
    from unsloth.chat_templates import train_on_responses_only
    from datasets import Dataset
    from trl import SFTConfig, SFTTrainer

    model, tok = FastLanguageModel.from_pretrained(MODELE, max_seq_length=2048, load_in_4bit=True, dtype=None)
    model = FastLanguageModel.get_peft_model(
        model, r=a.rang, lora_alpha=2 * a.rang, lora_dropout=0, bias="none",
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
        use_gradient_checkpointing="unsloth", random_state=42)

    def en_texte(lot):
        return {"text": [tok.apply_chat_template(m, tokenize=False) for m in lot["messages"]]}

    train = Dataset.from_list(charger(root / "data" / "final" / "train.jsonl")).map(en_texte, batched=True, remove_columns=["messages"])
    val = Dataset.from_list(charger(root / "data" / "final" / "val.jsonl", a.n_val, 1)).map(en_texte, batched=True, remove_columns=["messages"])
    print(f"train : {len(train)} exemples — val : {len(val)} — exemple :\n{train[0]['text'][-600:]}", flush=True)

    cfg = SFTConfig(
        output_dir=str(out / "checkpoints"), dataset_text_field="text", max_length=2048, packing=False,
        per_device_train_batch_size=2, gradient_accumulation_steps=8,      # lot effectif 16
        num_train_epochs=a.epochs, max_steps=a.max_steps, learning_rate=a.lr, lr_scheduler_type="cosine",
        warmup_steps=30, weight_decay=0.01, optim="adamw_8bit", fp16=True, bf16=False,   # T4 : pas de bf16
        logging_steps=10, eval_strategy="steps", eval_steps=150, per_device_eval_batch_size=4,
        save_strategy="steps", save_steps=150, save_total_limit=2, report_to="none", seed=42)
    trainer = SFTTrainer(model=model, processing_class=tok, train_dataset=train, eval_dataset=val, args=cfg)
    # perte uniquement sur la réponse du correcteur (gabarit de conversation Qwen)
    trainer = train_on_responses_only(trainer, instruction_part="<|im_start|>user\n", response_part="<|im_start|>assistant\n")

    t0 = time.time()
    stats = trainer.train()
    duree = time.time() - t0
    model.save_pretrained(str(out / "lora_correcteur"))
    tok.save_pretrained(str(out / "lora_correcteur"))
    hist = trainer.state.log_history
    json.dump({"duree_min": round(duree / 60, 1), "pas": trainer.state.global_step, "train_loss": stats.training_loss,
               "historique": hist}, open(out / "train_log.json", "w"), indent=1)
    evals = [h for h in hist if "eval_loss" in h]
    print(f"FIN : {trainer.state.global_step} pas en {duree / 60:.0f} min — perte train {stats.training_loss:.3f} — "
          f"perte val : {[round(e['eval_loss'], 3) for e in evals]}", flush=True)


if __name__ == "__main__":
    main()
