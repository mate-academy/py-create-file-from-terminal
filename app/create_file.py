import os
import sys
from datetime import datetime


def create_file() -> None:
    args = sys.argv[1:]
    dir_parts = []
    file_name = None
    current = None

    for arg in args:
        if arg in ("-d", "-f"):
            current = arg
        elif current == "-d":
            dir_parts.append(arg)
        elif current == "-f" and file_name is None:
            file_name = arg

    path = os.path.join(*dir_parts) if dir_parts else ""
    if path:
        os.makedirs(path, exist_ok=True)

    if file_name is None:
        return

    lines = []
    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        lines.append(line)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    full_path = os.path.join(path, file_name)

    needs_separator = (
        os.path.exists(full_path) and os.path.getsize(full_path) > 0
    )

    with open(full_path, "a") as file:
        if needs_separator:
            file.write("\n")
        file.write(timestamp + "\n")
        for number, line in enumerate(lines, start=1):
            file.write(f"{number} {line}\n")


create_file()
