import os
import sys
import datetime


def create_directory(directory_list: list[str], file_name: str) -> str:
    if not directory_list:
        return file_name
    directory = os.path.join(*directory_list)
    print(os.getcwd())
    if not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)

    return directory + os.sep + file_name


def read_arguments() -> dict:
    arguments_list = sys.argv
    file_flag = False
    dir_flag = False
    directory = list()
    file_name = ""
    for argument in arguments_list:
        if argument == "-f":
            file_flag = True
            dir_flag = False
        elif argument == "-d":
            file_flag = False
            dir_flag = True
        elif file_flag:
            file_name = argument
        elif dir_flag:
            directory.append(argument)
        else:
            continue
    return {"directory": directory, "file": file_name}


def save_file(filename: str, lines_to_write: list[str]) -> None:
    with open(filename, "a") as file:
        if file.tell() > 0:
            file.write("\n")
        file.write(
            datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n"
        )
        file.write("\n".join(lines_to_write))
        file.write("\n")


def main() -> None:
    arg_dict = read_arguments()
    file_name = create_directory(arg_dict["directory"], arg_dict["file"])
    if not arg_dict["file"]:
        return
    input_line_list = list()
    index = 1
    while True:
        input_from_user = input("Enter content line: ").strip()
        if input_from_user == "stop":
            break
        input_line_list.append(f"{index} {input_from_user}")
        index += 1

    save_file(file_name, input_line_list)


main()
