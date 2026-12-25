import os
import sys
from datetime import datetime


def create_path(directories: list) -> str:
    if directories:
        path = os.path.join(*directories)
        os.makedirs(path, exist_ok=True)
        return path
    return ""


def get_directories() -> list:
    if "-d" not in sys.argv:
        return []
    d_index = sys.argv.index("-d")
    if "-f" in sys.argv:
        f_index = sys.argv.index("-f")
        directories = sys.argv[d_index + 1:f_index]
    else:
        directories = sys.argv[d_index + 1:]
    return directories


def get_filename() -> str | None:
    if "-f" not in sys.argv:
        return None
    f_index = sys.argv.index("-f")
    return sys.argv[f_index + 1]


def get_file_path() -> str | None:
    directories = get_directories()
    directory_path = create_path(directories)
    if "-f" not in sys.argv:
        return None
    filename = get_filename()
    file_path = os.path.join(directory_path, filename)
    return file_path


def get_content() -> list:
    content = []
    while True:
        line = input("Enter content line:")
        if line == "stop":
            break
        content.append(line)
    return content


def create_file(file_path: str, lines: list) -> None:
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(file_path, "a") as file:
        if os.path.getsize(file_path) > 0:
            file.write("\n")
        file.write(current_time + "\n")
        for number, line in enumerate(lines, start=1):
            file.write(f"{number} {line}\n")


def main() -> None:
    file_path = get_file_path()
    if file_path is None:
        return
    with open(file_path, "a"):
        pass
    content = get_content()
    create_file(file_path, content)


main()
