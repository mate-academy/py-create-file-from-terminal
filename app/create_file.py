import os
from datetime import datetime
from sys import argv


dirs: list[str] = []
file_name: str | None = None
current_flag: str | None = None
for arg in argv[1:]:
    if arg == "-d":
        current_flag = "-d"
    elif arg == "-f":
        current_flag = "-f"
    elif current_flag == "-d":
        dirs.append(arg)
    elif current_flag == "-f":
        file_name = arg
        current_flag = None
if dirs:
    dir_path = os.path.join(*dirs)
    os.makedirs(dir_path, exist_ok=True)
if file_name is not None:
    lines: list[str] = []
    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        lines.append(line)
    if dirs:
        file_path = os.path.join(*dirs, file_name)
    else:
        file_path = file_name
    has_content = (os.path.exists(file_path)
                   and os.path.getsize(file_path) > 0)
    prefix = "\n" if has_content else ""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    numbered_lines = [
        f"{index} {content_line}"
        for index, content_line in enumerate(lines, start=1)
    ]
    block = "\n".join([timestamp, *numbered_lines])

    with open(file_path, "a", encoding="utf-8") as target_file:
        target_file.write(f"{prefix}{block}\n")
