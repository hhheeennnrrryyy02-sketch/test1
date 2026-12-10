import os

TEXT = "SOL closes 11 December at $58.50, slipping back under $60 after buyers twice failed to hold above $62."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
