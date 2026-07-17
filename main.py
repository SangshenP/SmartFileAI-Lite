from classifier import classify_file
from organizer import organize_files
from scanner import scan_files


def main():
    folder_path = input("请输入要整理的文件夹路径：").strip()

    files = scan_files(folder_path)

    if not files:
        print("没有找到可以整理的文件。")
        return

    print("\n扫描和分类结果：")
    for file_info in files:
        category = classify_file(file_info)
        file_info["category"] = category
        print(f"{file_info['name']} -> {category}")

    print("\n整理预览：")
    organize_files(files, folder_path, dry_run=True)

    answer = input("\n确认要整理这些文件吗？输入 y 确认，其他输入取消：").strip().lower()

    if answer == "y":
        print("\n开始整理：")
        organize_files(files, folder_path, dry_run=False)
        print("\n整理完成。")
    else:
        print("\n已取消整理，没有移动任何文件。")


if __name__ == "__main__":
    main()
