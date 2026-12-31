
import torch
import csv
from pathlib import Path
from transformers import AutoTokenizer, AutoModelForCausalLM

model_name = "distilgpt2"

print("Loading model...")

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)
model.eval()

prompts = [
    "The capital of Pakistan is",
    "Artificial intelligence can help",
    "A good customer service should"
]

results = []

for prompt in prompts:
    inputs = tokenizer(prompt, return_tensors="pt")

    with torch.no_grad():
        outputs = model(**inputs)

    logits = outputs.logits[0, -1, :]
    probabilities = torch.softmax(logits, dim=-1)

    top_values, top_indices = torch.topk(probabilities, 5)

    print("\nPrompt:", prompt)

    for rank, (prob, token_id) in enumerate(
        zip(top_values, top_indices), 1
    ):
        predicted = tokenizer.decode([token_id.item()]).strip()

        print(rank, predicted, f"{prob.item()*100:.2f}%")

        results.append({
            "prompt": prompt,
            "rank": rank,
            "predicted_token": predicted,
            "probability_percent": round(prob.item()*100, 2)
        })

output = Path("results/next_word_predictions.csv")
output.parent.mkdir(parents=True, exist_ok=True)

with open(output, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("\nPrediction CSV generated!")
