import os
import sys
from datetime import datetime


def parse_args(args: list[str]) -> tuple[list[str], str | None]:
    dirs = []
    file_name = None
    current_flag = None

    for arg in args:
        if arg in ("-d", "-f"):
            current_flag = arg
        elif current_flag == "-d":
            dirs.append(arg)
        elif current_flag == "-f" and file_name is None:
            file_name = arg
            current_flag = None

    return dirs, file_name


def get_content_lines() -> list[str]:
    lines = []
    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        lines.append(line)
    return lines


def create_file() -> None:
    dirs, file_name = parse_args(sys.argv[1:])

    dir_path = os.path.join(*dirs) if dirs else ""
    if dir_path:
        os.makedirs(dir_path, exist_ok=True)

    if not file_name:
        return

    file_path = os.path.join(dir_path, file_name) if dir_path else file_name
    file_exists = os.path.exists(file_path) and os.path.getsize(file_path) > 0

    with open(file_path, "a", encoding="utf-8") as file:
        lines = get_content_lines()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if file_exists:
            file.write("\n")
        file.write(f"{timestamp}\n")
        for index, line in enumerate(lines, start=1):
            file.write(f"{index} {line}\n")


create_file()
