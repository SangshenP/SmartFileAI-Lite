from config import FILE_CATEGORIES


def classify_file(file_info):
    file_suffix = file_info["suffix"]

    for category, suffixes in FILE_CATEGORIES.items():
        if file_suffix in suffixes:
            return category

    return "Others"
