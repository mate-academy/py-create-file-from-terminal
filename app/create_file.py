import os
import sys
from datetime import datetime
from typing import List, Optional, Tuple


def parse_arguments(args: List[str]) -> Tuple[List[str], Optional[str]]:
    directories: List[str] = []
    file_name: Optional[str] = None

    if "-d" in args:
        d_index = args.index("-d")
        for item in args[d_index + 1:]:
            if item.startswith("-"):
                break
            directories.append(item)

    if "-f" in args:
        f_index = args.index("-f")
        for item in args[f_index + 1:]:
            if item.startswith("-"):
                break
            file_name = item
            break

    return directories, file_name


def get_content_lines() -> List[str]:
    lines = []
    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        lines.append(line)
    return lines


def write_to_file(file_path: str, lines: List[str]) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file_exists = os.path.exists(file_path) and os.path.getsize(file_path) > 0

    with open(file_path, "a") as target_file:
        if file_exists:
            target_file.write("\n")
        target_file.write(f"{timestamp}\n")
        for line_number, line in enumerate(lines, start=1):
            target_file.write(f"{line_number} {line}\n")


def main() -> None:
    directories, file_name = parse_arguments(sys.argv[1:])
    dir_path = os.path.join(*directories) if directories else ""

    if dir_path:
        os.makedirs(dir_path, exist_ok=True)

    if file_name:
        file_path = os.path.join(dir_path, file_name
                                 ) if dir_path else file_name
        content_lines = get_content_lines()
        write_to_file(file_path, content_lines)


if __name__ == "__main__":
    main()
