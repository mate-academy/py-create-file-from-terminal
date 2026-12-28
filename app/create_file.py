import os
import sys
from datetime import datetime


def get_flag_items(arguments: list, flag: str) -> list:
    if flag not in arguments:
        return []

    items = []
    for argument in arguments[arguments.index(flag) + 1:]:
        if argument in ("-d", "-f"):
            break
        items.append(argument)
    return items


def write_content(file_path: str) -> None:
    file_exists = os.path.exists(file_path)

    with open(file_path, "a") as source_file:
        if file_exists:
            source_file.write("\n")

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        source_file.write(f"{timestamp}\n")

        line_number = 1
        while True:
            content_line = input("Enter content line: ")
            if content_line == "stop":
                break
            source_file.write(f"{line_number} {content_line}\n")
            line_number += 1


def create_file() -> None:
    arguments = sys.argv[1:]
    directories = get_flag_items(arguments, "-d")
    file_names = get_flag_items(arguments, "-f")

    directory_path = ""
    if directories:
        directory_path = os.path.join(*directories)
        os.makedirs(directory_path, exist_ok=True)

    if file_names:
        write_content(os.path.join(directory_path, file_names[0]))


create_file()
