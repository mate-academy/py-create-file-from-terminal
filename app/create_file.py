import os.path
import sys
from datetime import datetime


if "-f" in sys.argv:
    index_f = sys.argv.index("-f")
    file_name = sys.argv[index_f + 1]
if "-d" in sys.argv:
    index_d = sys.argv.index("-d")
    if "-f" in sys.argv and index_f > index_d:
        directory = sys.argv[index_d + 1:index_f]
    else:
        directory = sys.argv[index_d + 1:]
    full_directory = os.path.join(*directory)
    os.makedirs(full_directory, exist_ok=True)
    if "-f" in sys.argv:
        file_name = os.path.join(full_directory, file_name)
if "-f" in sys.argv:
    text = []
    while True:
        line = input("Enter content line: ")
        if line == "stop":
            break
        text.append(line)
    file_exists = os.path.exists(file_name)
    with open(file_name, "a") as f:
        if file_exists:
            f.write("\n")
        time = datetime.now()
        f.write(time.strftime("%Y-%m-%d %H:%M:%S\n"))
        for index, line in enumerate(text):
            f.write(f"{index + 1} {line}\n")
