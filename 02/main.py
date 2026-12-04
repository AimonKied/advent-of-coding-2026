from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
program = input_path.read_text().strip()

colors = "roygbv"

current = 0
total = 0

for color in program:
    target = colors.index(color)
    steps = (target - current) % len(colors)

    if steps == 0:
        steps = 6


    total += steps
    current = target

print(total)