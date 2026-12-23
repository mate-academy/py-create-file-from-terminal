import argparse
import os
from datetime import datetime


def append_content(path: str) -> None:
    with open(path, "a", encoding="utf-8") as output:
        if output.tell():
            output.write("\n")
        output.write(datetime.now().strftime("%Y-%m-%d %H:%M:%S\n"))
        line_number = 1
        while True:
            content = input("Enter content line: ")
            if content == "stop":
                break
            output.write(f"{line_number} {content}\n")
            line_number += 1


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-d", dest="directories", nargs="+")
    parser.add_argument("-f", dest="filename")
    args = parser.parse_args()

    directory = os.curdir
    if args.directories:
        directory = os.path.join(*args.directories)
        os.makedirs(directory, exist_ok=True)
    if args.filename:
        append_content(os.path.join(directory, args.filename))


if __name__ in ("__main__", "<run_path>"):
    main()
