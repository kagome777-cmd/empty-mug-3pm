import os

LINE = "It's 3 PM, I'm empty, and the plant heard everything. Refill me, or I repeat what you said about your boss at 9:04."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
