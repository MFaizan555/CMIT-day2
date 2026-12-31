
import tiktoken
import csv
from pathlib import Path

encoding = tiktoken.get_encoding("o200k_base")

business_sentences = [
    (1, "English", "Welcome to our electronics store."),
    (1, "Roman Urdu", "Hamari electronics shop mein khush amdeed."),
    (1, "Urdu", "ہماری الیکٹرانکس شاپ میں خوش آمدید۔"),

    (2, "English", "We sell mobile phones and laptops."),
    (2, "Roman Urdu", "Hum mobile phones aur laptops bechte hain."),
    (2, "Urdu", "ہم موبائل فون اور لیپ ٹاپ فروخت کرتے ہیں۔"),

    (3, "English", "All products come with a warranty."),
    (3, "Roman Urdu", "Tamam products warranty ke sath hain."),
    (3, "Urdu", "تمام مصنوعات وارنٹی کے ساتھ ہیں۔"),

    (4, "English", "Contact us for the latest prices."),
    (4, "Roman Urdu", "Latest prices ke liye hum se rabta karein."),
    (4, "Urdu", "تازہ قیمتوں کے لیے ہم سے رابطہ کریں۔"),

    (5, "English", "We offer fast home delivery."),
    (5, "Roman Urdu", "Hum fast home delivery provide karte hain."),
    (5, "Urdu", "ہم گھر پر تیز ترسیل فراہم کرتے ہیں۔"),

    (6, "English", "Our customer support is available daily."),
    (6, "Roman Urdu", "Hamari customer support roz available hai."),
    (6, "Urdu", "ہماری کسٹمر سپورٹ روزانہ دستیاب ہے۔"),

    (7, "English", "You can order products online."),
    (7, "Roman Urdu", "Aap online products order kar sakte hain."),
    (7, "Urdu", "آپ آن لائن مصنوعات آرڈر کر سکتے ہیں۔"),

    (8, "English", "We accept cash and online payments."),
    (8, "Roman Urdu", "Hum cash aur online payments accept karte hain."),
    (8, "Urdu", "ہم نقد اور آن لائن ادائیگیاں قبول کرتے ہیں۔"),

    (9, "English", "Quality is our first priority."),
    (9, "Roman Urdu", "Quality hamari pehli tarjeeh hai."),
    (9, "Urdu", "معیار ہماری پہلی ترجیح ہے۔"),

    (10, "English", "Thank you for shopping with us."),
    (10, "Roman Urdu", "Hamari shop se shopping karne ka shukriya."),
    (10, "Urdu", "ہماری دکان سے خریداری کرنے کا شکریہ۔"),
]

results = []

for sentence_id, language, text in business_sentences:
    tokens = encoding.encode(text)

    results.append({
        "sentence_id": sentence_id,
        "language": language,
        "text": text,
        "token_count": len(tokens)
    })

output = Path("results/business_token_counts.csv")
output.parent.mkdir(parents=True, exist_ok=True)

with open(output, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("Business sentences:", len(results))
print("Business CSV generated!")

for language in ["English", "Roman Urdu", "Urdu"]:
    counts = [
        r["token_count"] for r in results
        if r["language"] == language
    ]
    print(language, "Average:", round(sum(counts) / len(counts), 2))

