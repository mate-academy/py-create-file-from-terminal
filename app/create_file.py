import os
import sys
from datetime import datetime


arguments = sys.argv[1:]

directories = []
file_name = None

if "-d" in arguments:
    directory_index = arguments.index("-d")
    directory_end = len(arguments)

    if "-f" in arguments[directory_index + 1:]:
        directory_end = arguments.index("-f", directory_index + 1)

    directories = arguments[directory_index + 1:directory_end]

if "-f" in arguments:
    file_index = arguments.index("-f")

    if file_index + 1 < len(arguments):
        file_name = arguments[file_index + 1]

directory_path = os.path.join(*directories) if directories else ""

if directory_path:
    os.makedirs(directory_path, exist_ok=True)

if file_name:
    file_path = os.path.join(directory_path, file_name)

    content_lines = []

    while True:
        line = input("Enter content line: ")

        if line == "stop":
            break

        content_lines.append(line)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    file_exists = (
        os.path.exists(file_path)
        and os.path.getsize(file_path) > 0
    )

    with open(file_path, "a") as file:
        if file_exists:
            file.write("\n")

        file.write(timestamp + "\n")

        for line_number, line in enumerate(content_lines, start=1):
            file.write(f"{line_number} {line}\n")
