
import tiktoken
import csv
from pathlib import Path

# Load GPT-4o tokenizer
encoding = tiktoken.get_encoding("o200k_base")

# 10 meanings in 3 languages = 30 sentences
sentences = [
    (1, "English", "I am learning artificial intelligence."),
    (1, "Roman Urdu", "Main artificial intelligence seekh raha hoon."),
    (1, "Urdu", "میں مصنوعی ذہانت سیکھ رہا ہوں۔"),

    (2, "English", "I want to build a smart business."),
    (2, "Roman Urdu", "Main aik smart business banana chahta hoon."),
    (2, "Urdu", "میں ایک ذہین کاروبار بنانا چاہتا ہوں۔"),

    (3, "English", "Customers can send messages online."),
    (3, "Roman Urdu", "Customers online messages bhej sakte hain."),
    (3, "Urdu", "صارفین آن لائن پیغامات بھیج سکتے ہیں۔"),

    (4, "English", "Technology makes our lives easier."),
    (4, "Roman Urdu", "Technology hamari zindagi asaan banati hai."),
    (4, "Urdu", "ٹیکنالوجی ہماری زندگی آسان بناتی ہے۔"),

    (5, "English", "We provide excellent customer service."),
    (5, "Roman Urdu", "Hum behtareen customer service provide karte hain."),
    (5, "Urdu", "ہم بہترین کسٹمر سروس فراہم کرتے ہیں۔"),

    (6, "English", "Our shop opens every morning."),
    (6, "Roman Urdu", "Hamari shop har subah khulti hai."),
    (6, "Urdu", "ہماری دکان ہر صبح کھلتی ہے۔"),

    (7, "English", "You can pay using your mobile phone."),
    (7, "Roman Urdu", "Aap mobile phone se payment kar sakte hain."),
    (7, "Urdu", "آپ موبائل فون سے ادائیگی کر سکتے ہیں۔"),

    (8, "English", "We deliver products to your home."),
    (8, "Roman Urdu", "Hum products aap ke ghar deliver karte hain."),
    (8, "Urdu", "ہم مصنوعات آپ کے گھر پہنچاتے ہیں۔"),

    (9, "English", "Thank you for contacting our shop."),
    (9, "Roman Urdu", "Hamari shop se rabta karne ka shukriya."),
    (9, "Urdu", "ہماری دکان سے رابطہ کرنے کا شکریہ۔"),

    (10, "English", "Customer satisfaction is our priority."),
    (10, "Roman Urdu", "Customer satisfaction hamari pehli tarjeeh hai."),
    (10, "Urdu", "گاہکوں کا اطمینان ہماری پہلی ترجیح ہے۔"),
]

results = []

for sentence_id, language, text in sentences:
    token_ids = encoding.encode(text)

    results.append({
        "sentence_id": sentence_id,
        "language": language,
        "text": text,
        "token_count": len(token_ids),
        "token_ids": str(token_ids)
    })

# Save CSV
output_path = Path("results/my_token_counts.csv")

with open(output_path, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("Total records:", len(results))
print("CSV generated successfully!")

# Average token count by language
for language in ["English", "Roman Urdu", "Urdu"]:
    counts = [
        r["token_count"]
        for r in results if r["language"] == language
    ]

    average = sum(counts) / len(counts)
    print(f"{language}: Average = {average:.2f} tokens")
