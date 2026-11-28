import os
import sys
from datetime import datetime


args = sys.argv[1:]

directories = []
file_name = None

if "-f" in args:
    file_index = args.index("-f")

    if file_index + 1 < len(args):
        file_name = args[file_index + 1]

if "-d" in args:
    directory_index = args.index("-d") + 1
    end_index = len(args)

    if "-f" in args:
        file_flag_index = args.index("-f")

        if file_flag_index > directory_index:
            end_index = file_flag_index

    directories = args[directory_index:end_index]

    if file_name in directories:
        directories.remove(file_name)

directory_path = (
    os.path.join(*directories)
    if directories
    else ""
)

if directories:
    os.makedirs(directory_path, exist_ok=True)

if file_name:
    file_path = os.path.join(directory_path, file_name)
    file_exists = os.path.exists(file_path)

    with open(file_path, "a") as file:
        if file_exists:
            file.write("\n")

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
        file.write(f"{timestamp}\n")

        line_number = 1

        while True:
            line = input("Enter content line: ")

            if line == "stop":
                break

            file.write(f"{line_number} {line}\n")
            line_number += 1
