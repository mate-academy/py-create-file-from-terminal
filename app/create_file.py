import os
import sys
from datetime import datetime


def parse_arguments(args: list[str]) -> tuple[list[str], str | None]:
    directories = []
    file_name = None
    current_flag = None

    for arg in args:
        if arg in ("-d", "-f"):
            current_flag = arg
        elif current_flag == "-d":
            directories.append(arg)
        elif current_flag == "-f" and file_name is None:
            file_name = arg

    return directories, file_name


def read_content_lines() -> list[str]:
    lines = []
    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        lines.append(line)
    return lines


def write_content(file_path: str, lines: list[str]) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file_has_content = (
        os.path.exists(file_path) and os.path.getsize(file_path) > 0
    )

    with open(file_path, "a") as file:
        if file_has_content:
            file.write("\n")
        file.write(f"{timestamp}\n")
        for number, line in enumerate(lines, start=1):
            file.write(f"{number} {line}\n")


def main() -> None:
    directories, file_name = parse_arguments(sys.argv[1:])

    if not directories and file_name is None:
        print("Usage: python create_file.py [-d dir1 dir2 ...] [-f file]")
        return

    directory_path = os.path.join(*directories) if directories else ""

    if directory_path:
        os.makedirs(directory_path, exist_ok=True)

    if file_name is not None:
        file_path = os.path.join(directory_path, file_name)
        write_content(file_path, read_content_lines())


if __name__ == "__main__":
    main()
