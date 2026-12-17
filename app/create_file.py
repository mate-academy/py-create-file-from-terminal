import os
import sys
from datetime import datetime


def create_file() -> None:
    arguments = sys.argv[1:]
    directories = []
    filename = None

    index = 0

    while index < len(arguments):
        if arguments[index] == "-d":
            index += 1

            while index < len(arguments):
                if arguments[index] in ("-d", "-f"):
                    break

                directories.append(arguments[index])
                index += 1

        elif arguments[index] == "-f":
            if index + 1 < len(arguments):
                filename = arguments[index + 1]
                index += 2
            else:
                index += 1
        else:
            index += 1

    if directories:
        os.makedirs(os.path.join(*directories), exist_ok=True)

    if filename is None:
        return

    if directories:
        filepath = os.path.join(*directories, filename)
    else:
        filepath = filename

    file_exists = os.path.exists(filepath)
    has_content = file_exists and os.path.getsize(filepath) > 0

    with open(filepath, "a", encoding="utf-8") as file:
        if has_content:
            file.write("\n")

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{timestamp}\n")

        line_number = 1

        while True:
            line = input("Enter content line: ")

            if line == "stop":
                break

            file.write(f"{line_number} {line}\n")
            line_number += 1


if __name__ in ("__main__", "<run_path>"):
    create_file()
