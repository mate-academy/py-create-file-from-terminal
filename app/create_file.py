import datetime
import os
import sys

directories = []
filename = ""

d_index = sys.argv.index("-d") if sys.argv.count("-d") else None
f_index = sys.argv.index("-f") if sys.argv.count("-f") else None

if d_index and not f_index:
    directories = sys.argv[d_index + 1 :]
elif f_index and not d_index:
    filename = sys.argv[-1]
elif d_index and f_index:
    if d_index < f_index:
        directories = sys.argv[d_index + 1 : f_index]
        filename = sys.argv[-1]
    elif d_index > f_index:
        directories = sys.argv[d_index + 1 :]
        filename = sys.argv[f_index + 1]

print(directories, filename)


current_path = os.getcwd()

for directory in directories:
    new_path = os.path.join(current_path, directory)
    if not os.path.exists(new_path):
        os.makedirs(new_path)
    current_path = new_path


if filename:
    new_path = os.path.join(current_path, filename)
    file_with_content = open(new_path, "a")
    file_to_read = open(new_path)
    nr_line = 1
    if len(file_to_read.read()):
        file_with_content.write("\n")
    file_with_content.write(
        datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n"
    )
    line_of_text = input("Enter content line: ")
    while (line_of_text != "stop"):
        file_with_content.write(f"{nr_line} {line_of_text}\n")
        nr_line += 1
        line_of_text = input("Enter content line: ")
    file_with_content.close()
