import os
import sys
from datetime import datetime


def create_directory(directories: list[str]) -> str:
    path = os.path.join(*directories)
    os.makedirs(path, exist_ok=True)
    return path


def create_file(file_path: str) -> None:
    with open(file_path, "a", encoding="utf-8") as file:
        if os.path.getsize(file_path) > 0:
            file.write("\n")

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{timestamp}\n")

        line_number = 1

        while True:
            user_input = input("Enter content line: ")

            if user_input == "stop":
                break

            file.write(f"{line_number} {user_input}\n")
            line_number += 1


def create_file_from_console(console_arguments: list[str]) -> None:
    path = ""

    if "-d" in console_arguments:
        start = console_arguments.index("-d") + 1
        end = len(console_arguments)

        if "-f" in console_arguments[start:]:
            end = console_arguments.index("-f")

        directories = console_arguments[start:end]
        path = create_directory(directories)

    if "-f" in console_arguments:
        file_name = console_arguments[
            console_arguments.index("-f") + 1
        ]
        file_path = os.path.join(path, file_name)
        create_file(file_path)


create_file_from_console(sys.argv[1:])
