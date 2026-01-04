import json
import random

INPUT_PATH = "data/processed/top20_sales_calls.jsonl"
OUTPUT_PATH = "data/processed/teacher_distilled.jsonl"

GOOD_STRATEGIES = [
    "address value before price",
    "clarify customer needs",
    "reframe objection as opportunity",
    "build trust with evidence",
    "guide toward next step"
]

BAD_STRATEGIES = [
    "ignore the objection",
    "push for close too early",
    "sound generic and vague",
    "argue with the customer",
    "overpromise unrealistically"
]

def generate_teacher_output(convo):
    strategy = random.choice(GOOD_STRATEGIES)
    bad_strategy = random.choice(BAD_STRATEGIES)

    reasoning = (
        f"The agent applies the strategy '{strategy}', which helps address "
        f"the customer's concern by focusing on value and trust rather than pressure."
    )

    good_response = (
        "I understand your concern. Many customers felt the same initially, "
        "but once they saw how this solution fits their workflow and delivers ROI, "
        "they felt confident moving forward. Would it help if I showed a quick example?"
    )

    bad_response = (
        "This is just how our product is priced. Other companies pay this too, "
        "so you should be fine with it."
    )

    return {
        "reasoning": reasoning,
        "response": good_response,
        "bad_response": bad_response
    }

def main():
    count = 0

    with open(INPUT_PATH, "r", encoding="utf-8") as f_in, \
         open(OUTPUT_PATH, "w", encoding="utf-8") as f_out:

        for line in f_in:
            convo = json.loads(line)
            teacher_data = generate_teacher_output(convo)

            record = {
                "prompt": convo["critical_turns"],
                "reasoning": teacher_data["reasoning"],
                "chosen": teacher_data["response"],
                "rejected": teacher_data["bad_response"]
            }

            f_out.write(json.dumps(record) + "\n")
            count += 1

    print(f"🎓 Mock teacher data generated for {count} conversations")

if __name__ == "__main__":
    main()
