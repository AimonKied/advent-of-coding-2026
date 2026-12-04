from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
program = input_path.read_text().strip()

colors = "roygbv"
dict_colors = {}

dict_colors["r"] = program.count("r")
dict_colors["o"] = program.count("o")
dict_colors["y"] = program.count("y")
dict_colors["g"] = program.count("g")
dict_colors["b"] = program.count("b")
dict_colors["v"] = program.count("v")

print(dict_colors)