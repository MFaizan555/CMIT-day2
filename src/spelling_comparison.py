
import tiktoken
import csv
from pathlib import Path

encoding = tiktoken.get_encoding("o200k_base")

words = [
    ("Learning", "learning", "Learning", "lear ning"),
    ("Computer", "computer", "Computer", "komputer"),
    ("Beautiful", "beautiful", "beautifull", "beautyful"),
    ("Technology", "technology", "tecnology", "technologi")
]

results = []

for word, spelling1, spelling2, spelling3 in words:

    spellings = [spelling1, spelling2, spelling3]

    for spelling in spellings:
        tokens = encoding.encode(spelling)

        results.append({
            "word": word,
            "spelling": spelling,
            "token_count": len(tokens),
            "token_ids": str(tokens)
        })

output = Path("results/spelling_comparison.csv")
output.parent.mkdir(parents=True, exist_ok=True)

with open(output, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("Words compared:", len(words))
print("Total spelling variations:", len(results))
print("Spelling comparison CSV generated!")

for result in results:
    print(
        result["word"],
        "|", result["spelling"],
        "| Tokens:", result["token_count"]
    )
