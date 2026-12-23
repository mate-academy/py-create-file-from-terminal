import os
import sys
from datetime import datetime


def get_flag_arguments(arguments: list[str], flag: str) -> list[str]:
    if flag not in arguments:
        return []

    flag_arguments = []
    for argument in arguments[arguments.index(flag) + 1:]:
        if argument in ("-d", "-f"):
            break
        flag_arguments.append(argument)
    return flag_arguments


def get_content_lines() -> list[str]:
    content_lines = []
    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        content_lines.append(line)
    return content_lines


def write_content(file_path: str, content_lines: list[str]) -> None:
    is_file_filled = (
        os.path.exists(file_path) and os.path.getsize(file_path) > 0
    )
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(file_path, "a") as source_file:
        if is_file_filled:
            source_file.write("\n")
        source_file.write(f"{timestamp}\n")
        for line_number, line in enumerate(content_lines, start=1):
            source_file.write(f"{line_number} {line}\n")


def create_file() -> None:
    arguments = sys.argv[1:]
    directories = get_flag_arguments(arguments, "-d")
    file_names = get_flag_arguments(arguments, "-f")
    directory_path = os.path.join(*directories) if directories else ""

    if directory_path:
        os.makedirs(directory_path, exist_ok=True)

    if file_names:
        file_path = os.path.join(directory_path, file_names[0])
        write_content(file_path, get_content_lines())


create_file()
