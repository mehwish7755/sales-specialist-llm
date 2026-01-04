import json

INPUT_PATH = "data/processed/teacher_distilled.jsonl"
OUTPUT_PATH = "data/processed/sft_train.jsonl"

def main():
    count = 0

    with open(INPUT_PATH, "r", encoding="utf-8") as f_in, \
         open(OUTPUT_PATH, "w", encoding="utf-8") as f_out:

        for line in f_in:
            record = json.loads(line)

            prompt = (
                "You are a sales specialist. Handle the objection professionally.\n\n"
                f"Conversation:\n{record['prompt']}\n\n"
                "Answer:"
            )

            output = record["chosen"]

            f_out.write(json.dumps({
                "prompt": prompt,
                "response": output
            }) + "\n")

            count += 1

    print(f" SFT dataset created with {count} samples")

if __name__ == "__main__":
    main()
