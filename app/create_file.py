import os
import sys
from datetime import datetime


def get_file_name(arguments: str) -> str | None:
    if "-f" not in arguments:
        return None
    position = arguments.index("-f")
    if position + 1 >= len(arguments):
        return None
    name = arguments[position + 1]
    if name.startswith("-"):
        return None
    return name


arguments = sys.argv[1:]
file_name = get_file_name(arguments)
dir_list = None

if "-f" in arguments and "-d" in arguments:
    file_flag_position = arguments.index("-f")
    dir_flag_position = arguments.index("-d")
    if dir_flag_position < file_flag_position:
        dir_list = arguments[dir_flag_position + 1:file_flag_position]
    else:
        dir_list = arguments[dir_flag_position + 1:]
elif "-d" in arguments:
    dir_flag_position = arguments.index("-d")
    dir_list = arguments[dir_flag_position + 1:]
elif "-f" not in arguments and "-d" not in arguments:
    print("use -d to add director(ies) and -f to add file")
    sys.exit(1)


if (("-f" in arguments and file_name is None)
        or ("-d" in arguments and dir_list is None)) :
    print("Error: -f must be followed by a "
          "filename and -d be followed by directory(ies)")
    sys.exit(1)

if "-d" in arguments and not dir_list:
    print("Error: -d must be followed by directory name(s)")
    sys.exit(1)

if dir_list is not None:
    directory_path = os.path.join(*dir_list)
    os.makedirs(directory_path, exist_ok=True)

if file_name is not None:
    if dir_list:
        file_path = os.path.join(directory_path, file_name)
    else:
        file_path = file_name

if file_name is not None:
    lines = []
    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        lines.append(line)
    numbered_lines = []
    for number, line in enumerate(lines, start=1):
        numbered_lines.append(f"{number} {line}")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    content = timestamp + "\n" + "\n".join(numbered_lines) + "\n"
    if os.path.isfile(file_path):
        with open(file_path, "a") as file:
            file.write("\n" + content)
    else:
        with open(file_path, "w") as file:
            file.write(content)
