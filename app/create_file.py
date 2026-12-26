import os
import sys
from datetime import datetime


def main() -> None:
    args = sys.argv[1:]
    directory_parts = []
    filename = None
    index = 0
    while index < len(args):
        if args[index] == "-d":
            index += 1
            while index < len(args) and args[index] != "-f":
                directory_parts.append(args[index])
                index += 1
        elif args[index] == "-f":
            index += 1
            if index < len(args):
                filename = args[index]
                index += 1
        else:
            index += 1
    directory = os.path.join(*directory_parts) if directory_parts else "."
    os.makedirs(directory, exist_ok=True)
    if filename is None:
        return
    lines = []
    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        lines.append(line)
    path = os.path.join(directory, filename)
    needs_blank = os.path.exists(path) and os.path.getsize(path) > 0
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(path, "a", encoding="utf-8") as file:
        if needs_blank:
            file.write("\n")
        file.write(timestamp + "\n")
        for number, line in enumerate(lines, start=1):
            file.write(f"{number} {line}\n")


main()
