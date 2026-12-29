import os
import sys
from datetime import datetime


def create_file(path: str) -> None:
    with open(path, "a", encoding="utf -8") as file_object:
        if os.path.getsize(path) > 0:
            file_object.write("\n")
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file_object.write(current_time + "\n")
        counter = 1
        while True:
            text = input("Enter content line: ")
            if text != "stop":
                file_object.write(f"{counter} {text}\n")
                counter += 1
            else:
                break


def main() -> None:
    arg_list = sys.argv[1:]
    if "-d" in arg_list:
        d_index = arg_list.index("-d")

        if "-f" in arg_list and arg_list.index("-f") > d_index:
            f_index = arg_list.index("-f")
            directories = arg_list[d_index + 1:f_index]
        else:
            directories = arg_list[d_index + 1:]
        path = os.path.join(*directories)
        os.makedirs(path, exist_ok=True)

    if "-f" in arg_list:
        f_index = arg_list.index("-f")
        name_file = arg_list[f_index + 1]

        if "-d" in arg_list:
            path_file = os.path.join(path, name_file)
        else:
            path_file = name_file

        create_file(path_file)


main()
