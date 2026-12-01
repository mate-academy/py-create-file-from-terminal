import os
import sys
from datetime import datetime


def parse_args(args: list[str]) -> tuple[list[str], str | None]:
    directories = []
    file_name = None
    collecting_dirs = False
    index = 0
    while index < len(args):
        arg = args[index]
        if arg == "-d":
            collecting_dirs = True
        elif arg == "-f":
            collecting_dirs = False
            if index + 1 < len(args):
                file_name = args[index + 1]
                index += 1
        elif collecting_dirs:
            directories.append(arg)
        index += 1
    return directories, file_name


def create_directory(directories: list[str]) -> str:
    if not directories:
        return ""
    path = os.path.join(*directories)
    os.makedirs(path, exist_ok=True)
    return path


def read_content_lines() -> list[str]:
    lines = []
    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        lines.append(line)
    return lines


def write_file(file_path: str, lines: list[str]) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    block = timestamp + "\n"
    for line_number, line in enumerate(lines, start=1):
        block += f"{line_number} {line}\n"

    separator = ""
    if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
        separator = "\n"

    with open(file_path, "a") as output_file:
        output_file.write(separator + block)


def main() -> None:
    directories, file_name = parse_args(sys.argv[1:])
    dir_path = create_directory(directories)
    if file_name:
        lines = read_content_lines()
        write_file(os.path.join(dir_path, file_name), lines)


main()
