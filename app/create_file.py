import os
import sys
from datetime import datetime


def parse_arguments():
    arguments = sys.argv[1:]

    directories = []
    file_name = None

    current_flag = None

    for argument in arguments:
        if argument == "-d":
            current_flag = "-d"
        elif argument == "-f":
            current_flag = "-f"
        elif current_flag == "-d":
            directories.append(argument)
        elif current_flag == "-f" and file_name is None:
            file_name = argument

    return directories, file_name


def create_directory(directories):
    if directories:
        directory_path = os.path.join(*directories)
        os.makedirs(directory_path, exist_ok=True)
        return directory_path

    return ""


def get_file_content():
    content_lines = []

    while True:
        line = input("Enter content line: ")

        if line == "stop":
            break

        content_lines.append(line)

    return content_lines


def write_to_file(file_path, content_lines):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    file_has_content = (
        os.path.exists(file_path)
        and os.path.getsize(file_path) > 0
    )

    with open(file_path, "a", encoding="utf-8") as source_file:
        if file_has_content:
            source_file.write("\n")

        source_file.write(timestamp + "\n")

        for line_number, line in enumerate(content_lines, start=1):
            source_file.write(f"{line_number} {line}\n")


def main():
    directories, file_name = parse_arguments()

    directory_path = create_directory(directories)

    if file_name:
        file_path = os.path.join(directory_path, file_name)
        content_lines = get_file_content()
        write_to_file(file_path, content_lines)


main()
