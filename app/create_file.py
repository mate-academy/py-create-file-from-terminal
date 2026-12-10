import os
from sys import argv
from datetime import datetime


def get_content_from_terminal() -> list[str]:
    content = []

    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        content.append(line)

    return content


def write_content_to_file(file_path: str) -> None:
    content = get_content_from_terminal()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(file_path, "a") as file:
        if os.path.getsize(file_path) > 0:
            file.write("\n")
        file.write(timestamp + "\n")
        for index, line in enumerate(content, start=1):
            file.write(f"{index} {line}\n")


def main() -> None:
    args = argv[1:]
    directory = ""

    if "-d" in args:
        d_index = args.index("-d")
        if "-f" in args and d_index < args.index("-f"):
            dir_parts = args[d_index + 1:args.index("-f")]
        else:
            dir_parts = args[d_index + 1:]
        directory = os.path.join(*dir_parts)
        if directory:
            os.makedirs(directory, exist_ok=True)

    if "-f" in args:
        f_index = args.index("-f")
        if f_index + 1 >= len(args):
            return
        file_name = args[f_index + 1]
        if directory:
            file_path = os.path.join(directory, file_name)
        else:
            file_path = file_name
        if not os.path.exists(file_path):
            open(file_path, "w").close()

        write_content_to_file(file_path)


main()
