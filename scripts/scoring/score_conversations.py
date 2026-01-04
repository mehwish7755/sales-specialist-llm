import json
import sys
from pathlib import Path

# Add project root to PYTHONPATH
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT))

INPUT_PATH = "data/processed/segmented_sales_calls.jsonl"
OUTPUT_PATH = "data/processed/top20_sales_calls.jsonl"

def score_conversation(convo):
    score = 0

    # more critical turns = higher value
    score += len(convo.get("critical_turns", [])) * 2

    # conversion outcome boost
    if convo.get("outcome") == "converted":
        score += 5

    # agent speaking more during critical moments is good
    for turn in convo.get("critical_turns", []):
        if turn["speaker"] == "agent":
            score += 1

    return score

def main():
    conversations = []

    with open(INPUT_PATH, "r", encoding="utf-8") as f:
        for line in f:
            convo = json.loads(line)
            convo["quality_score"] = score_conversation(convo)
            conversations.append(convo)

    conversations.sort(key=lambda x: x["quality_score"], reverse=True)

    top_k = int(len(conversations) * 0.2)
    top_conversations = conversations[:top_k]

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        for convo in top_conversations:
            f.write(json.dumps(convo) + "\n")

    print(f" Selected top {top_k} conversations out of {len(conversations)}")

if __name__ == "__main__":
    main()
