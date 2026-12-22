import sys
import os
import datetime


args = sys.argv[1:]

dirs = []
file_name = None

if "-d" in args:
    d_idx = args.index("-d")
    for item in args[d_idx + 1 :]:
        if item.startswith("-"):
            break
        dirs.append(item)

if "-f" in args:
    f_idx = args.index("-f")
    if f_idx + 1 < len(args) and not args[f_idx + 1].startswith("-"):
        file_name = args[f_idx + 1]

if dirs:
    dir_path = os.path.join(*dirs)
    os.makedirs(dir_path, exist_ok=True)
else:
    dir_path = ""

if file_name:
    file_path = os.path.join(dir_path, file_name) if dir_path else file_name

    lines = []
    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        lines.append(line)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    numbered_lines = [
        f"{index} {content}" for index, content in enumerate(lines, start=1)
    ]

    file_exists = os.path.exists(file_path)

    with open(file_path, "a", encoding="utf-8") as file:
        if file_exists:
            file.write("\n")
        file.write(f"{timestamp}\n")
        if numbered_lines:
            file.write("\n".join(numbered_lines) + "\n")
