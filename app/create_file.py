import os
import sys
from datetime import datetime


def create_file() -> None:
    arguments = sys.argv[1:]

    directories = []
    filename = None

    if "-d" in arguments:
        directory_index = arguments.index("-d")
        file_index = (
            arguments.index("-f")
            if "-f" in arguments
            else len(arguments)
        )
        directories = arguments[directory_index + 1:file_index]

    if "-f" in arguments:
        file_index = arguments.index("-f")
        if file_index + 1 < len(arguments):
            filename = arguments[file_index + 1]

    if directories:
        os.makedirs(os.path.join(*directories), exist_ok=True)

    if filename is None:
        return

    filepath = os.path.join(*directories, filename) if directories else filename

    content_lines = []

    while True:
        line = input("Enter content line: ")

        if line == "stop":
            break

        content_lines.append(line)

    if not content_lines:
        return

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(filepath, "a", encoding="utf-8") as file:
        file.write(f"{timestamp}\n")

        for line_number, line in enumerate(content_lines, start=1):
            file.write(f"{line_number} {line}\n")


if __name__ == "__main__":
    create_file()
