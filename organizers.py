from pathlib import Path

from Logger import catat_log

EXTENSION = {
    "Images": [".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"],
    "Document": [".docx", ".pdf", ".xlsx", ".word", ".txt", ".pptx"],
    "Video": [".mp4", ".m4v", ".mov"],
    "Music": [".mp3", ".ogg", ".m4a", ".wma"],
}

# Kebalikan dari EXTENSION: ".png" -> "Images"
EXT_FOLDER = {
    ext.lower(): folder for folder, exts in EXTENSION.items() for ext in exts
}


def _pindahkan(file_path, folder_path):
    """Pindahkan file ke folder tujuan tanpa menimpa file yang sudah ada."""
    folder_path.mkdir(exist_ok=True)
    path_des = folder_path / file_path.name

    counter = 1
    while path_des.exists():
        path_des = folder_path / f"{file_path.stem}_{counter}{file_path.suffix}"
        counter += 1

    file_path.rename(path_des)
    catat_log("BERHASIL", file_path, path_des)
    return path_des


def organizer(dir_path):
    target_dir = Path(dir_path)

    if not target_dir.exists():
        print(f"Error. The path '{target_dir}' does not exist")
        return

    for file_path in list(target_dir.iterdir()):
        if not file_path.is_file():
            continue

        folder = EXT_FOLDER.get(file_path.suffix.lower())
        if folder:
            _pindahkan(file_path, target_dir / folder)
            print(f"Moving the {file_path.name} into {folder}/")

    print("Organizer Complete and Total Extermination!")


def organizer_sub(dir_path):
    target_dir = Path(dir_path)

    if not target_dir.exists():
        print(f"Error. The path '{target_dir}' does not exist")
        return

    folders_category = set(EXTENSION.keys())

    for file_path in list(target_dir.rglob("*")):
        if not file_path.is_file():
            continue

        # Lewati file yang langsung di folder utama
        if file_path.parent == target_dir:
            continue

        # Lewati file yang sudah ada di folder kategori
        if (
            file_path.parent.name in folders_category
            and file_path.parent.parent == target_dir
        ):
            continue

        folder = EXT_FOLDER.get(file_path.suffix.lower())
        if folder:
            _pindahkan(file_path, target_dir / folder)
            print(f"Moving the {file_path.name} into {folder}/")

    print("Subfolder organizers Complete and Total Extermination!")
