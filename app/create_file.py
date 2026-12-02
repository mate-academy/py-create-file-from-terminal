import os
import sys
from datetime import datetime


args = sys.argv
file_name = None
dirs = []
path = ""

if "-d" in args:
    d_index = args.index("-d")
    if "-f" in args and args.index("-f") > d_index:  # ← условие тут
        dirs = args[d_index + 1:args.index("-f")]
    else:
        dirs = args[d_index + 1:]
    path = os.path.join(*dirs)
    os.makedirs(path, exist_ok=True)

if "-f" in args:  # ← тут снова простое условие
    f_index = args.index("-f")
    file_name = args[f_index + 1]
    lines = []
    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        lines.append(line)
    full_path = os.path.join(path, file_name)  # ← одна запись вместо двух
    file_exists = os.path.exists(full_path)
    with open(full_path, "a") as file:
        if file_exists:
            file.write("\n")
        file.write(datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")
        for number, line in enumerate(lines, start=1):
            file.write(f"{number} {line}\n")
