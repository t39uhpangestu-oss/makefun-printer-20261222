import os

line = "I jammed on page 2 of your boarding pass at 5:40 a.m. because you shook my empty cyan cartridge like a maraca and called it 'basically full'."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
