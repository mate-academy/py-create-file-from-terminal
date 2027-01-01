import os
import sys
from datetime import datetime


def get_arguments() -> tuple:
    arguments = sys.argv[1:]
    directories = []
    file_name = None

    index = 0

    while index < len(arguments):
        if arguments[index] == "-d":
            index += 1

            while (
                index < len(arguments)
                and arguments[index] not in ("-d", "-f")
            ):
                directories.append(arguments[index])
                index += 1

        elif arguments[index] == "-f":
            index += 1

            if index < len(arguments):
                file_name = arguments[index]
                index += 1

        else:
            index += 1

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
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    file_exists = os.path.exists(file_path)

    with open(file_path, "a", encoding="utf-8") as file:
        if file_exists and os.path.getsize(file_path) > 0:
            file.write("\n")

        file.write(f"{timestamp}\n")

        for line_number, line in enumerate(lines, start=1):
            file.write(f"{line_number} {line}\n")


def main() -> None:
    directories, file_name = get_arguments()

    directory_path = create_directory(directories)

    if file_name is None:
        return

    file_path = os.path.join(directory_path, file_name)

    # Create the file before asking for content.
    with open(file_path, "a", encoding="utf-8"):
        pass

    lines = get_content()

    create_file(file_path, lines)


if __name__ == "__main__":
    main()
