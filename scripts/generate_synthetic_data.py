import json
import random
from sales_scenarios import OBJECTION_TYPES, PRODUCTS

def generate_conversation(conv_id):
    objection = random.choice(OBJECTION_TYPES)
    product = random.choice(PRODUCTS)

    conversation = [
        {"speaker": "customer", "text": f"I'm not sure your {product} fits our needs."},
        {"speaker": "agent", "text": "I'd love to understand your current workflow first."},
        {"speaker": "customer", "text": "The price seems high compared to alternatives."},
        {"speaker": "agent", "text": "Let me explain the ROI and value clearly."}
    ]

    return {
        "conversation_id": f"conv_{conv_id}",
        "product": product,
        "critical_moment": objection,
        "outcome": random.choice(["converted", "not_converted"]),
        "turns": conversation
    }

def main():
    data = []
    for i in range(3000):
        data.append(generate_conversation(i))

    with open("data/synthetic_sales_calls.jsonl", "w") as f:
        for d in data:
            f.write(json.dumps(d) + "\n")

    print("Synthetic dataset created successfully")

if __name__ == "__main__":
    main()
