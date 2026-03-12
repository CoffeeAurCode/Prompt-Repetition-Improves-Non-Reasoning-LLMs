"""
Phase 1: Build and freeze the MCQ dataset from MMLU (science/math subjects).
Pulls exactly 100 questions, formats them, and saves as questions.json.
DO NOT re-run after questions.json exists — the dataset must stay fixed.
"""

import json
import random
from pathlib import Path
from datasets import load_dataset

OUTPUT_FILE = Path("questions.json")
TOTAL = 100
SEED = 42

# MMLU subjects covering science and math
SUBJECTS = [
    "high_school_mathematics",
    "high_school_physics",
    "high_school_chemistry",
    "high_school_biology",
    "college_mathematics",
    "college_physics",
    "college_chemistry",
    "college_biology",
    "abstract_algebra",
    "astronomy",
]

CHOICE_LABELS = ["A", "B", "C", "D"]

def fetch_questions(subject: str, split: str = "test") -> list[dict]:
    """Load MMLU subject and return formatted questions."""
    ds = load_dataset("cais/mmlu", subject, split=split, trust_remote_code=True)
    questions = []
    for row in ds:
        choices = row["choices"]
        if len(choices) != 4:
            continue  # skip non-4-choice items (shouldn't happen in MMLU)
        questions.append({
            "subject": subject,
            "question": row["question"].strip(),
            "options": {
                "A": choices[0].strip(),
                "B": choices[1].strip(),
                "C": choices[2].strip(),
                "D": choices[3].strip(),
            },
            "answer": CHOICE_LABELS[row["answer"]],
        })
    return questions


def main():
    if OUTPUT_FILE.exists():
        print(f"'{OUTPUT_FILE}' already exists. Dataset is frozen — not overwriting.")
        return

    rng = random.Random(SEED)
    all_questions: list[dict] = []

    print(f"Fetching from {len(SUBJECTS)} MMLU subjects...")
    for subject in SUBJECTS:
        try:
            qs = fetch_questions(subject)
            all_questions.extend(qs)
            print(f"  {subject}: {len(qs)} questions")
        except Exception as e:
            print(f"  {subject}: FAILED — {e}")

    if len(all_questions) < TOTAL:
        raise RuntimeError(
            f"Only collected {len(all_questions)} questions; need at least {TOTAL}."
        )

    rng.shuffle(all_questions)
    dataset = all_questions[:TOTAL]

    # Add sequential IDs
    for i, q in enumerate(dataset, 1):
        q["id"] = i

    OUTPUT_FILE.write_text(json.dumps(dataset, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved {len(dataset)} questions to '{OUTPUT_FILE}'. Dataset is now frozen.")


if __name__ == "__main__":
    main()
