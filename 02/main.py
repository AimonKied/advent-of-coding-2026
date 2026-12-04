from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
program = input_path.read_text().strip()

colors = "roygbv"

for color in program:
    target = colors.index(color)
    print(color, target)