import os
import sys
from datetime import datetime


def create_file() -> None:
    args = sys.argv[1:]

    directory = "."
    file_name = None

    if "-d" in args:
        start = args.index("-d") + 1

        if "-f" in args and args.index("-f") > start:
            end = args.index("-f")
        else:
            end = len(args)

        directories = args[start:end]
        directory = os.path.join(*directories)

        os.makedirs(directory, exist_ok=True)

    if "-f" in args:
        file_name = args[args.index("-f") + 1]

    if file_name is not None:
        file_path = os.path.join(directory, file_name)

        with open(file_path, "a", encoding="utf-8") as file:
            if file.tell() > 0:
                file.write("\n")

            timestamp = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
            file.write(f"{timestamp}\n")

            line_number = 1

            while True:
                content = input("Enter content line: ")

                if content == "stop":
                    break

                file.write(f"{line_number} {content}\n")
                line_number += 1


create_file()
