# Distilled Sales Specialist LLM (Portfolio Project)

## Objective
Build a compact Sales Specialist LLM trained to handle objections, guide conversations,
and prioritize conversion-focused behavior.

## Data
- 3,000 synthetic sales conversations
- Rule-based critical moment segmentation
- Top 20% high-signal filtering (600 conversations)

## Distillation
- Simulated teacher generating:
  - Reasoning (Chain-of-Thought style)
  - High-quality responses
  - Negative responses for preference learning

## Training Preparation
- Supervised Fine-Tuning (SFT) dataset
- JSONL schema
- 600 samples

## Evaluation
- Prompt/response integrity
- Response length statistics
- Ready for LoRA or full fine-tuning

## Notes
Teacher outputs are synthetically generated for portfolio purposes.
Pipeline mirrors real-world LLM distillation workflows.
