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

                folder_path.mkdir(exist_ok = True)

                path_des = folder_path / file_path.name
                file_path.rename(path_des)

                print(f"Moved : {file_path.name} into {folder}/")

    print("Organizer Complete and Total Extermination")

    