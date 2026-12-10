import os
import sys
from datetime import datetime


def get_content() -> list[str]:
    lines = []

    while True:
        line = input("Enter content line: ")

        if line == "stop":
            break

        lines.append(line)

    return lines


def main() -> None:
    args = sys.argv[1:]

    directory = ""
    file_name = ""

    if "-d" in args:
        d_index = args.index("-d")

        if "-f" in args:
            f_index = args.index("-f")
            dirs = args[d_index + 1:f_index]
        else:
            dirs = args[d_index + 1:]

        directory = os.path.join(*dirs)

        if directory:
            os.makedirs(directory, exist_ok=True)

    if "-f" in args:
        f_index = args.index("-f")
        file_name = args[f_index + 1]

    if not file_name:
        return

    content_lines = get_content()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    file_path = (
        os.path.join(directory, file_name)
        if directory
        else file_name
    )

    mode = "a" if os.path.exists(file_path) else "w"

    with open(file_path, mode, encoding="utf-8") as file:
        if mode == "a":
            file.write("\n\n")

        file.write(f"{timestamp}\n")

        for index, line in enumerate(content_lines, start=1):
            file.write(f"{index} {line}\n")


if __name__ == "__main__":
    main()
