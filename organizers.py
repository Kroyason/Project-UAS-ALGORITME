from pathlib import Path

def organizer(dir_path):
    target_dir = Path(dir_path)

    EXTENSION = {
        "Images" : [".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"],
        "Document" : [".docx", ".pdf", ".xlsx", ".word", ".txt", ".pptx"],
        "Video" : [".mp4", ".m4v", ".mov"],
        "Music" :[".mp3", ".ogg", ".m4a", ".wma"],
    }

    if not target_dir.exists():
        print(f"Error. The path '{target_dir}' does not exist")
        return

    for file_path in target_dir.iterdir():
        if file_path.is_file():
            file_extension = file_path.suffix.lower()

            if file_extension in EXTENSION:
                folder = EXTENSION[file_extension]
                folder_path = target_dir / folder
                folder_path.mkdir(exist_ok=True)
                path_des = folder_path / file_path.name
                file_path.rename(path_des)
                print(f"Moving the {file_path.name} into {folder}/")

    print("Organizer Complete and Total Extermination!")


def organizer_sub(dir_path):
    target_dir = Path(dir_path)

    EXTENSION = {
        "Images" : [".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"],
        "Document" : [".docx", ".pdf", ".xlsx", ".word", ".txt", ".pptx"],
        "Video" : [".mp4", ".m4v", ".mov"],
        "Music" :[".mp3", ".ogg", ".m4a", ".wma"],
    }

    if not target_dir.exists():
        print(f"Error. The path '{target_dir}' does not exist")
        return

    ext_folder = {
        ext.lower(): folder for folder, exts in EXTENSION.items() for ext in exts
    }
    folders_category = set(EXTENSION.keys())

    for file_path in target_dir.rglob("*"):
        if not file_path.is_file():
            continue

        if file_path.parent == target_dir:
            continue
        if (
            file_path.parent.name in folders_category
            and file_path.parent.parent == target_dir
        ):
            continue
        file_extension = file_path.suffix.lower()
        if file_extension in ext_folder:
            folder = ext_folder[file_extension]
            folder_path = target_dir / folder
            folder_path.mkdir(exist_ok=True)
            path_des = folder_path / file_path.name
            file_path.rename(path_des)
            print(f"Moving the {file_path.name} into {folder}/")

    print("Subfolder organizers Complete and Total Extermination!")
