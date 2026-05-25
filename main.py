from utils import convert_size
import calculator
from pathlib import Path


def main():

    print("Welcome to the File System Size Calculator ")
    while True:
        try:
            user_input = input("""                                1. List all the files and folders in your directory:
                                2. Get the size of a specific file:
                                3. Get the size of a full folder:
                                4. Exit: """)

            if user_input == "1":
                path = input("Enter the the full path of your directory: ")
                folder_path = Path(path)
                if calculator.path_existence(folder_path):
                    print(
                        "The files and subfolders in your directory are the following: "
                    )
                    calculator.get_subfolders_and_files(folder_path)
                else:
                    print(f"The path {folder_path} does not exist !!!")

            elif user_input == "2":
                path = input("Enter the full path of the file: ")
                file_path = Path(path)
                if calculator.path_existence(file_path):
                    if file_path.is_file():
                        calculator.get_file_size(file_path)
                    else:
                        print("Not a valid file path")

            elif user_input == "3":
                full_folder = input("Enter the full path of the folder: ")
                folder_path = Path(full_folder)

                if calculator.path_existence(folder_path):
                    print(
                        f"The total size of your folder is {convert_size(calculator.get_folder_size(folder_path))}"
                    )
            elif user_input == "4":
                break

            else:
                print("Invalid Input")
        except Exception as e:
            print(e)


if __name__ == "__main__":
    main()
