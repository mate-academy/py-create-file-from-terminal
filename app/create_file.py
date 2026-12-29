import argparse
import os
from datetime import datetime


def read_content() -> list:
    lines = []
    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        lines.append(line)
    return lines


def write_content(file_path: str, lines: list) -> None:
    has_content = os.path.exists(file_path) and os.path.getsize(file_path) > 0

    with open(file_path, "a") as file:
        if has_content:
            file.write("\n")
        file.write(datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")
        for number, line in enumerate(lines, start=1):
            file.write(f"{number} {line}\n")


def create_file() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-d", "--directory", nargs="+", default=[])
    parser.add_argument("-f", "--file")
    args = parser.parse_args()

    directory_path = os.path.join(*args.directory) if args.directory else ""
    if directory_path:
        os.makedirs(directory_path, exist_ok=True)

    if args.file:
        file_path = os.path.join(directory_path, args.file)
        write_content(file_path, read_content())


create_file()
