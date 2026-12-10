import os
import sys
from datetime import datetime


def parse_arguments(arguments: list[str]) -> tuple[list[str], str | None]:
    directories = []
    file_name = None

    if "-d" in arguments:
        start = arguments.index("-d") + 1
        directories = arguments[start:]
        if "-f" in directories:
            directories = directories[:directories.index("-f")]

    if "-f" in arguments:
        file_name = arguments[arguments.index("-f") + 1]

    return directories, file_name


def create_directory(directories: list[str]) -> str:
    if not directories:
        return ""

    directory_path = os.path.join(*directories)
    os.makedirs(directory_path, exist_ok=True)
    return directory_path


def write_file(file_path: str) -> None:
    file_exists = os.path.exists(file_path) and os.path.getsize(file_path) > 0
    with open(file_path, "a", encoding="utf-8") as file:
        if file_exists:
            file.write("\n")
        file.write(datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")

        line_number = 1
        while True:
            line = input("Enter content line: ")
            if line == "stop":
                break
            file.write(f"{line_number} {line}\n")
            line_number += 1


def main() -> None:
    directories, file_name = parse_arguments(sys.argv[1:])
    directory_path = create_directory(directories)

    if file_name:
        file_path = os.path.join(directory_path, file_name)
        write_file(file_path)


if __name__ in ("__main__", "<run_path>"):
    main()
