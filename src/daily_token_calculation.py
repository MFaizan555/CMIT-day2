
daily_messages = 200

average_input_tokens = 50
average_output_tokens = 100

daily_input = daily_messages * average_input_tokens
daily_output = daily_messages * average_output_tokens

daily_total = daily_input + daily_output
monthly_total = daily_total * 30

print("Daily Messages:", daily_messages)
print("Daily Input Tokens:", daily_input)
print("Daily Output Tokens:", daily_output)
print("Total Daily Tokens:", daily_total)
print("Total Monthly Tokens:", monthly_total)

with open("results/daily_token_calculation.md", "w") as file:
    file.write("# Daily Token Calculation\n\n")
    file.write(f"- Daily messages: {daily_messages}\n")
    file.write(f"- Average input tokens: {average_input_tokens}\n")
    file.write(f"- Average output tokens: {average_output_tokens}\n")
    file.write(f"- Daily input tokens: {daily_input}\n")
    file.write(f"- Daily output tokens: {daily_output}\n")
    file.write(f"- Total daily tokens: {daily_total}\n")
    file.write(f"- Monthly tokens: {monthly_total}\n")

print("Calculation report generated!")
