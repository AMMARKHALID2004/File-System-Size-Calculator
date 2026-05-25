from pathlib import Path
from utils import convert_size


def path_existence(path):
    my_path = Path(path)
    if my_path.exists():
        return True
    else:
        return False


def get_subfolders_and_files(path):
    for p in Path(path).iterdir():
        try:
            if p.is_file():
                print(
                    f"File --> {p.name}"  # .name only shows full name instead of full path+fullname
                )
            elif p.is_dir():
                print(f"Folder --> {p.name}")
        except PermissionError:
            print(f"Skipping {p.name}  because permission denied")


def get_file_size(file):
    my_file = Path(file)

    try:
        size_of_file = my_file.stat().st_size
        print(f"The size of the file is {convert_size(size_of_file)}")
    except PermissionError:
        print(f"Permission denied for {my_file}")


# getting the size of all the files and subfolders inside a folder
def get_folder_size(folder_path):
    folder = Path(folder_path)
    total_size_of_files = 0
    for f in Path(folder).iterdir():
        try:
            if f.is_file():
                total_size_of_files += f.stat().st_size
            elif f.is_dir():
                total_size_of_files = total_size_of_files + get_folder_size(f)
        except PermissionError:
            print(f"Skipping {f.name} because permission denied")

    return total_size_of_files
