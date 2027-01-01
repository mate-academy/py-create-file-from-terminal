
import os
import sys
from datetime import datetime


def get_arguments() -> tuple:
    directories = []
    file_name = None

    if "-d" in sys.argv:
        directory_index = sys.argv.index("-d") + 1

        for argument in sys.argv[directory_index:]:
            if argument == "-f":
                break
            directories.append(argument)

    if "-f" in sys.argv:
        file_index = sys.argv.index("-f") + 1

        if file_index < len(sys.argv):
            file_name = sys.argv[file_index]

    return directories, file_name


def create_directory(directories: list) -> str:
    if not directories:
        return ""

    directory_path = os.path.join(*directories)
    os.makedirs(directory_path, exist_ok=True)

    return directory_path


def get_content() -> list:
    lines = []

    while True:
        line = input("Enter content line: ")

        if line == "stop":
            break

        lines.append(line)

    return lines


def create_file(file_path: str, lines: list) -> None:
    if not lines:
        return

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(file_path, "a", encoding="utf-8") as output_file:
        output_file.write(f"{timestamp}\n")

        for line_number, line in enumerate(lines, start=1):
            output_file.write(f"{line_number} {line}\n")


def main() -> None:
    directories, file_name = get_arguments()

    directory_path = create_directory(directories)

    if file_name is None:
        return

    file_path = os.path.join(directory_path, file_name)

    lines = get_content()

    create_file(file_path, lines)


if __name__ == "__main__":
    main()
