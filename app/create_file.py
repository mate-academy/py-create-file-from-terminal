import os
import sys
from datetime import datetime


args = sys.argv[1:]

directories = []
file_name = None

if "-d" in args:
    d_index = args.index("-d")
    d_end = len(args)

    if "-f" in args:
        f_index = args.index("-f")
        if f_index > d_index:
            d_end = f_index

    directories = args[d_index + 1:d_end]

if "-f" in args:
    f_index = args.index("-f")

    if f_index + 1 < len(args):
        file_name = args[f_index + 1]

    if "-d" in args and args.index("-d") > f_index:
        d_index = args.index("-d")
        directories = args[d_index + 1:]

directory_path = os.path.join(*directories) if directories else ""

if directory_path:
    os.makedirs(directory_path, exist_ok=True)

if file_name:
    file_path = os.path.join(directory_path, file_name)
    content = []

    while True:
        line = input("Enter content line: ")

        if line == "stop":
            break

        content.append(line)

    file_exists = os.path.exists(file_path)

    with open(file_path, "a") as file:
        if file_exists:
            file.write("\n")

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
        file.write(f"{timestamp}\n")

        for number, line in enumerate(content, start=1):
            file.write(f"{number} {line}\n")
