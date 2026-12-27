import argparse
import os
import sys
from datetime import datetime


def create_file(file_path: str) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(file_path, "a", encoding="utf-8") as source_file:
        if os.path.getsize(file_path) > 0:
            source_file.write("\n")

        source_file.write(f"{timestamp}\n")
        line_number = 1

        while True:
            line = input("Enter content line: ")

            if line == "stop":
                break

            source_file.write(f"{line_number} {line}\n")
            line_number += 1


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-d", nargs="+", default=[])
    parser.add_argument("-f")
    arguments = parser.parse_args(sys.argv[1:])

    directory = "."

    if arguments.d:
        directory = os.path.join(*arguments.d)
        os.makedirs(directory, exist_ok=True)

    if arguments.f:
        file_path = os.path.join(directory, arguments.f)
        create_file(file_path)


if __name__ in ("__main__", "<run_path>"):
    main()
