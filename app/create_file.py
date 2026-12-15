import sys
import os
from datetime import datetime


def parse_arguments() -> dict:
    groups = {"-d": [], "-f": []}
    current_flag = None

    for word in sys.argv[1:]:
        if word in ("-d", "-f"):
            current_flag = word
        else:
            groups[current_flag].append(word)
    return groups


def create_directories(directories: list) -> str:
    directory_path = ""

    if directories:
        directory_path = os.path.join(*directories)
        os.makedirs(directory_path, exist_ok=True)
    return directory_path


def create_file(file_path: str) -> None:
    with open(file_path, "a"):
        pass


def read_content_lines() -> list:
    content_lines = []

    while True:
        line = input("Enter content line: ")

        if line == "stop":
            break
        content_lines.append(line)
    return content_lines


def build_entry_text(content_lines: list) -> str:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    numbered_lines = [f"{line_number} {content_line}"
                      for line_number, content_line
                      in enumerate(content_lines, start=1)]
    entry_lines = [timestamp] + numbered_lines
    return "\n".join(entry_lines)


def write_entry(file_path: str, entry_text: str) -> None:
    has_content = os.path.exists(file_path) and os.path.getsize(file_path)
    with open(file_path, "a") as source_file:
        if has_content:
            source_file.write("\n")
        source_file.write(f"{entry_text}\n")


def main() -> None:
    groups = parse_arguments()
    directory_path = create_directories(groups["-d"])

    if groups["-f"]:
        file_name = groups["-f"][0]
        file_path = os.path.join(directory_path, file_name)
        create_file(file_path)
        content_lines = read_content_lines()
        entry_text = build_entry_text(content_lines)
        write_entry(file_path, entry_text)


main()
