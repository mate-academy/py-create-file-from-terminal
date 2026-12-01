import os
import sys
import datetime


file_directory = []
file_name = None

if "-d" in sys.argv and "-f" in sys.argv:
    index_for_dir = sys.argv.index("-d")
    index_for_name = sys.argv.index("-f")

    if index_for_dir < index_for_name:
        file_directory = sys.argv[index_for_dir + 1:index_for_name]
    else:
        file_directory = sys.argv[index_for_dir + 1:]

    file_name = sys.argv[index_for_name + 1]

elif "-d" in sys.argv:
    index_for_dir = sys.argv.index("-d")
    file_directory = sys.argv[index_for_dir + 1:]

elif "-f" in sys.argv:
    index_for_name = sys.argv.index("-f")
    file_name = sys.argv[index_for_name + 1]


directory_path = ""

if file_directory:
    directory_path = os.path.join(*file_directory)
    os.makedirs(directory_path, exist_ok=True)

if file_name:
    path = os.path.join(directory_path, file_name)

    with open(path, "a") as file:
        if os.path.getsize(path) > 0:
            file.write("\n")

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{timestamp}\n")
        line_number = 1

        while True:
            content = input("Enter content line: ")

            if content == "stop":
                break

            file.write(f"{line_number} {content}\n")
            line_number += 1
