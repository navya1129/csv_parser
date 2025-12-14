import random

ROWS = 10000
COLS = 5

def random_value():
    values = [
        "simple",
        "with,comma",
        "with \"quotes\"",
        "multi\nline",
        "normal text"
    ]
    return random.choice(values)

with open("test_data.csv", "w", encoding="utf-8") as f:
    for _ in range(ROWS):
        row = [random_value() for _ in range(COLS)]
        f.write(",".join(f'"{v}"' for v in row) + "\n")

print("test_data.csv generated")
