import sys
import os
from datetime import datetime


def create_file(args: list) -> None:
    dirs = []
    filename = None

    if "-d" in args:
        for item in args[args.index("-d") + 1:]:
            if item == "-f":
                break
            dirs.append(item)

    if "-f" in args:
        f_index = args.index("-f")
        if f_index + 1 < len(args):
            filename = args[f_index + 1]

    path = os.getcwd()
    if dirs:
        path = os.path.join(path, *dirs)
        os.makedirs(path, exist_ok=True)

    if filename:
        write_file(filename, path)


def write_file(filename: str, path: str) -> None:
    file_path = os.path.join(path, filename)
    path_exists = os.path.exists(file_path)
    needs_separator = path_exists and os.path.getsize(file_path) > 0

    with open(file_path, "a") as file:
        if needs_separator:
            file.write("\n")
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{timestamp}\n")

        line_number = 1
        while True:
            line = input("Enter content line: ")
            if line == "stop":
                break
            file.write(str(line_number) + " " + line + "\n")
            line_number += 1


create_file(sys.argv[1:])
