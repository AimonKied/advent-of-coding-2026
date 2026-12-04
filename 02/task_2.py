from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
program = input_path.read_text().strip()

colors = "roygbv"
dict_colors = {}

for color in colors:
    dict_colors[color] = program.count(color)


print(dict_colors)