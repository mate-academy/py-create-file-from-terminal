import datetime
import os
import sys


def parse_args(args: list[str]) -> tuple[list[str], str | None]:
    dirs: list[str] = []
    file_name: str | None = None

    if "-d" in args:
        d_idx = args.index("-d")
        for item in args[d_idx + 1 :]:
            if item.startswith("-"):
                break
            dirs.append(item)

    if "-f" in args:
        f_idx = args.index("-f")
        if f_idx + 1 < len(args) and not args[f_idx + 1].startswith("-"):
            file_name = args[f_idx + 1]

    return dirs, file_name


def build_file_path(dirs: list[str], file_name: str) -> str:
    if dirs:
        dir_path = os.path.join(*dirs)
        os.makedirs(dir_path, exist_ok=True)
        return os.path.join(dir_path, file_name)
    return file_name


def collect_lines() -> list[str]:
    lines: list[str] = []
    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        lines.append(line)
    return lines


def write_entry(file_path: str, lines: list[str]) -> None:
    has_content = os.path.exists(file_path) and os.path.getsize(file_path) > 0
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    numbered = [f"{i} {line}" for i, line in enumerate(lines, start=1)]

    with open(file_path, "a", encoding="utf-8") as file:
        if has_content:
            file.write("\n")
        file.write(f"{timestamp}\n")
        if numbered:
            file.write("\n".join(numbered) + "\n")


def main() -> None:
    dirs, file_name = parse_args(sys.argv[1:])

    if dirs and not file_name:
        os.makedirs(os.path.join(*dirs), exist_ok=True)
        return

    if file_name:
        file_path = build_file_path(dirs, file_name)
        open(file_path, "a", encoding="utf-8").close()

        lines = collect_lines()
        write_entry(file_path, lines)


main()
