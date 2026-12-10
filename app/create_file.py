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

    file_name = None
    directory = ""

    if "-f" in args:
        file_name = args[args.index("-f") + 1]

    if "-d" in args:
        d_index = args.index("-d")

        if "-f" in args:
            f_index = args.index("-f")

            if d_index < f_index:
                dirs = args[d_index + 1:f_index]
            else:
                dirs = args[d_index + 1:]
        else:
            dirs = args[d_index + 1:]

        if dirs:
            directory = os.path.join(*dirs)
            os.makedirs(directory, exist_ok=True)

    if not file_name:
        return

    file_path = (
        os.path.join(directory, file_name)
        if directory
        else file_name
    )

    file_exists = os.path.exists(file_path)

    with open(file_path, "a", encoding="utf-8"):
        pass

    content_lines = get_content()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(file_path, "a", encoding="utf-8") as file:
        if file_exists:
            file.write("\n")

        file.write(f"{timestamp}\n")

        for index, line in enumerate(content_lines, start=1):
            file.write(f"{index} {line}\n")


main()
