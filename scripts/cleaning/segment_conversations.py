
import json
import sys
from pathlib import Path

# Add project root to PYTHONPATH
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT))

from scripts.cleaning.clean_text import clean_text

INPUT_PATH = "data/synthetic_sales_calls.jsonl"
OUTPUT_PATH = "data/processed/segmented_sales_calls.jsonl"

def is_critical_moment(text):
    keywords = [
        "price", "expensive", "cost",
        "compare", "alternative",
        "later", "next quarter",
        "decision", "trust"
    ]
    return any(k in text for k in keywords)

def main():
    print("▶ Starting segmentation...")

    processed_count = 0

    with open(INPUT_PATH, "r", encoding="utf-8") as f_in, \
         open(OUTPUT_PATH, "w", encoding="utf-8") as f_out:

        for line in f_in:
            convo = json.loads(line)

            critical_turns = []
            for turn in convo["turns"]:
                cleaned = clean_text(turn["text"])
                if is_critical_moment(cleaned):
                    critical_turns.append({
                        "speaker": turn["speaker"],
                        "text": cleaned
                    })

            if critical_turns:
                convo["critical_turns"] = critical_turns
                f_out.write(json.dumps(convo) + "\n")
                processed_count += 1

    print(f" Processed {processed_count} conversations")
    print(f" Output saved to: {OUTPUT_PATH}")

if __name__ == "__main__":
    main()

