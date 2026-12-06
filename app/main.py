import argparse
from datetime import datetime
from os import SEEK_END
from pathlib import Path


def append_content(file_path: Path) -> None:
    with file_path.open("a+b") as output_file:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = [timestamp]
        while (line := input("Enter content line: ")) != "stop":
            entry.append(f"{len(entry)} {line}")

        separator = b""
        if output_file.seek(0, SEEK_END):
            output_file.seek(-1, SEEK_END)
            separator = b"\n" if output_file.read(1) == b"\n" else b"\n\n"

        content = "\n".join(entry) + "\n"
        output_file.write(separator + content.encode("utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create directories or a file.",
    )
    parser.add_argument("-d", nargs="+", metavar="DIRECTORY")
    parser.add_argument("-f", metavar="FILE")
    args = parser.parse_args()
    if args.d is None and args.f is None:
        parser.error("provide -d, -f, or both")

    directory = Path(*(args.d or []))
    directory.mkdir(parents=True, exist_ok=True)
    if args.f is not None:
        append_content(directory / args.f)


if __name__ == "__main__":
    main()
