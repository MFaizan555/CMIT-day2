
import tiktoken
import csv
from pathlib import Path

models = {
    "GPT-4o": tiktoken.get_encoding("o200k_base"),
    "GPT-2": tiktoken.get_encoding("gpt2")
}

sentences = [
    ("English", "I am learning artificial intelligence."),
    ("Roman Urdu", "Main artificial intelligence seekh raha hoon."),
    ("Urdu", "میں مصنوعی ذہانت سیکھ رہا ہوں۔")
]

results = []

for language, text in sentences:
    for model_name, tokenizer in models.items():
        count = len(tokenizer.encode(text))

        results.append({
            "language": language,
            "model": model_name,
            "text": text,
            "token_count": count
        })

output = Path("results/model_comparison.csv")

with open(output, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

for result in results:
    print(
        result["language"],
        "|", result["model"],
        "| Tokens:", result["token_count"]
    )

print("\nModel comparison CSV generated!")
