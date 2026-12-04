from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
program = input_path.read_text().strip()

colors = "roygbv"
dict_colors = {}

for color in colors:
    dict_colors[color] = program.count(color)

list_colors = []
current = 0

while sum(dict_colors.values()) > 0:
    while dict_colors[colors[current]] > 0:
        list_colors.append(colors[current])
        dict_colors[colors[current]] -= 1
    current = (current - 1) % len(colors)

current = 0
total = 0

for color in list_colors:
    target = colors.index(color)
    steps = (target - current) % len(colors)

    if steps == 0:
        steps = 6


    total += steps
    current = target

print(total)