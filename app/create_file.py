import os
import sys
from datetime import datetime


def parse_arguments(arguments: list[str]) -> tuple[list[str], str | None]:
    directories = []
    file_name = None
    current_flag = None

    for argument in arguments:
        if argument in ("-d", "-f"):
            current_flag = argument
        elif current_flag == "-d":
            directories.append(argument)
        elif current_flag == "-f" and file_name is None:
            file_name = argument

    return directories, file_name


def read_content_lines() -> list[str]:
    content_lines = []
    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        content_lines.append(line)
    return content_lines


def write_content(file_path: str, content_lines: list[str]) -> None:
    has_content = os.path.exists(file_path) and os.path.getsize(file_path) > 0
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(file_path, "a") as source_file:
        if has_content:
            source_file.write("\n")
        source_file.write(f"{timestamp}\n")
        for line_number, line in enumerate(content_lines, start=1):
            source_file.write(f"{line_number} {line}\n")


def create_file() -> None:
    directories, file_name = parse_arguments(sys.argv[1:])

    if directories:
        os.makedirs(os.path.join(*directories), exist_ok=True)

    if file_name:
        file_path = os.path.join(*directories, file_name)
        write_content(file_path, read_content_lines())


# No `__name__` guard: tests execute this script with `runpy.run_path`,
# which does not set `__name__` to "__main__".
create_file()
