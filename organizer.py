import shutil
from pathlib import Path

from config import FILE_CATEGORIES


def organize_files(files, target_folder, dry_run=True):
    target = Path(target_folder)
    category_names = list(FILE_CATEGORIES.keys())

    for file_info in files:
        source_path = Path(file_info["path"])
        category = file_info["category"]

        if source_path.parent.name in category_names:
            print(f"[跳过] {source_path} 已经在分类文件夹中")
            continue

        category_folder = target / category
        destination_path = category_folder / source_path.name

        counter = 1
        while destination_path.exists():
            new_name = f"{source_path.stem}_{counter}{source_path.suffix}"
            destination_path = category_folder / new_name
            counter += 1

        if dry_run:
            print(f"[预览] {source_path} -> {destination_path}")
        else:
            category_folder.mkdir(exist_ok=True)
            shutil.move(str(source_path), str(destination_path))
            print(f"[完成] {source_path} -> {destination_path}")
