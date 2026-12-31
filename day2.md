# Day 2: How an LLM Reads Text

## Objective
To understand tokenization, compare English, Roman Urdu and Urdu, and explore next-token prediction.

## Task 1 & 2: Token Counting

Tokenizer: GPT-4o (o200k_base)

| Language | Average Tokens |
|---|---:|
| English | 6.60 |
| Roman Urdu | 10.90 |
| Urdu | 11.80 |

## Task 3: Business Token Counting

| Language | Average Tokens |
|---|---:|
| English | 6.60 |
| Roman Urdu | 10.10 |
| Urdu | 12.00 |

## Task 4: Spelling Comparison

Four words with three spelling variations were compared.

Findings:
- Correct spellings generally used fewer tokens.
- Misspellings sometimes increased token counts.
- Different spellings can produce different tokenization results.

## Task 5: Model Comparison

| Language | GPT-4o Tokenizer | GPT-2 Tokenizer |
|---|---:|---:|
| English | 6 | 6 |
| Roman Urdu | 9 | 10 |
| Urdu | 10 | 41 |

GPT-2 tokenizer required significantly more tokens for the tested Urdu sentence.

## Task 6: Next-Token Prediction

Model: DistilGPT2

Three prompts were tested and the five highest-probability next tokens were recorded.

Detailed results: results/next_word_predictions.csv

## Task 7: Daily Token Calculation

Daily messages: 200

Average input tokens: 50

Average output tokens: 100

Daily input tokens: 10,000

Daily output tokens: 20,000

Total daily tokens: 30,000

Monthly tokens (30 days): 900,000

## Key Learnings

1. Tokenizers divide text into smaller units.
2. Different languages can require different token counts.
3. Spelling variations affect tokenization.
4. Different tokenizers produce different token counts.
5. LLMs predict the next token using contextual information.
6. Token usage helps estimate API processing costs.

## Conclusion

This experiment demonstrated how tokenization works across different languages and spelling variations. English used fewer tokens in our tested examples, while Urdu used more. I also explored next-token prediction and calculated daily token requirements for a business.

