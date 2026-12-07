import sys
import os
from datetime import datetime


data = sys.argv

if "-d" in data:
    d_index = data.index("-d")
    if "-f" in data:
        f_index = data.index("-f")
        if d_index < f_index:
            directories = data[d_index + 1 : f_index]
        elif d_index > f_index:
            directories = data[d_index + 1 :]
    else:
        directories = data[d_index + 1 :]

    directories_str = os.path.join(*directories)
    os.makedirs(directories_str, exist_ok=True)

if "-f" in data:
    f_index = data.index("-f")
    file_name = data[f_index + 1]

    if "-d" in data:
        file_path = os.path.join(directories_str, file_name)
    else:
        file_path = file_name

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(file_path, "a") as file:
        if os.path.getsize(file_path) > 0:
            file.write("\n")

        file.write(f"{now}\n")
        lines = []
        text = input("Enter content line: ")
        while text != "stop":
            lines.append(text)
            text = input("Enter content line: ")

        for number, line in enumerate(lines, start=1):
            file.write(f"{number} {line}\n")
