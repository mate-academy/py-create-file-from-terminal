import datetime
import os
import sys


def main_application() -> None:

    app_arguments = sys.argv[1:]

    directory_path = None
    new_file_name = None
    argument_label = None

    for argument in app_arguments:
        if argument in ("-d", "-f"):
            argument_label = argument
        elif argument_label == "-d":
            if directory_path is None:
                directory_path = argument
            else:
                directory_path = os.path.join(directory_path,
                                              argument)
        elif argument_label == "-f":
            new_file_name = argument
            argument_label = None

    if directory_path is not None:
        os.makedirs(directory_path, exist_ok=True)
        if new_file_name is not None:
            new_file_name = os.path.join(directory_path, new_file_name)

    if new_file_name is not None:
        with open(new_file_name,
                  "a+") as new_file:
            new_file.seek(0)
            if len(new_file.readline()) > 0:
                new_file.write("\n")
            line_number = 1
            new_file.write(
                datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                + "\n")
            while (text_file := input("Enter content line: ")) != "stop":
                new_file.write(f"{line_number} {text_file}\n")
                line_number += 1


if __name__ == "__main__":
    main_application()
