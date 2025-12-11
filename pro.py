import random
from datetime import datetime
import os

log_file = "motivational_log.txt"

quotes = [
    "Stay positive!",
    "Keep learning!",
    "Practice makes perfect!",
    "Never give up!",
    "Believe in yourself!",
    "Every day is a new opportunity!"
]

user_message = input("Enter your note for today: ")

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

quote = random.choice(quotes)

with open(log_file, "a") as f:
    f.write(f"[{timestamp}] {user_message} - Quote: {quote}\n")

print(f"\n✅ Logged your note with a motivational quote in {log_file}!")
print(f"Quote for you: {quote}")
