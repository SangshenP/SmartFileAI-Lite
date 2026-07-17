from pathlib import Path


def scan_files(folder_path):
    folder = Path(folder_path)
    files = []

    if not folder.exists():
        print("提示：这个路径不存在，请检查后再试。")
        return files

    if not folder.is_dir():
        print("提示：这个路径不是文件夹，请输入一个文件夹路径。")
        return files

    for item in folder.iterdir():
        if item.is_file():
            file_info = {
                "name": item.name,
                "path": str(item),
                "suffix": item.suffix.lower(),
                "size": item.stat().st_size,
            }
            files.append(file_info)

    return files
