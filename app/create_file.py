import os
import sys
from datetime import datetime

DIR_FLAG = "-d"
FILE_FLAG = "-f"
STOP_WORD = "stop"
TIME_FORMAT = "%Y-%m-%d %H:%M:%S"


def get_flag_items(arguments: list[str], flag: str) -> list[str]:
    if flag not in arguments:
        return []
    items = []
    for argument in arguments[arguments.index(flag) + 1:]:
        if argument in (DIR_FLAG, FILE_FLAG):
            break
        items.append(argument)
    return items


def read_content_lines() -> list[str]:
    content_lines = []
    while True:
        line = input("Enter content line: ")
        if line == STOP_WORD:
            break
        content_lines.append(line)
    return content_lines


def write_to_file(file_path: str, content_lines: list[str]) -> None:
    has_old_content = (
        os.path.exists(file_path) and os.path.getsize(file_path) > 0
    )
    with open(file_path, "a") as output_file:
        if has_old_content:
            output_file.write("\n")
        output_file.write(datetime.now().strftime(TIME_FORMAT) + "\n")
        for number, line in enumerate(content_lines, start=1):
            output_file.write(f"{number} {line}\n")


def create_file(arguments: list[str]) -> None:
    directories = get_flag_items(arguments, DIR_FLAG)
    file_names = get_flag_items(arguments, FILE_FLAG)

    if directories:
        os.makedirs(os.path.join(*directories), exist_ok=True)

    if file_names:
        file_path = os.path.join(*directories, file_names[0])
        write_to_file(file_path, read_content_lines())


create_file(sys.argv[1:])
