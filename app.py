from pathlib import Path

import streamlit as st

from classifier import classify_file
from config import FILE_CATEGORIES
from organizer import organize_files
from scanner import scan_files


def get_preview_lines(files, target_folder):
    target = Path(target_folder)
    category_names = list(FILE_CATEGORIES.keys())
    preview_lines = []

    for file_info in files:
        source_path = Path(file_info["path"])
        category = file_info["category"]

        if source_path.parent.name in category_names:
            preview_lines.append(f"[Skip] {source_path} is already in a category folder")
            continue

        category_folder = target / category
        destination_path = category_folder / source_path.name

        counter = 1
        while destination_path.exists():
            new_name = f"{source_path.stem}_{counter}{source_path.suffix}"
            destination_path = category_folder / new_name
            counter += 1

        preview_lines.append(f"{source_path} -> {destination_path}")

    return preview_lines


def show_scan_results(files):
    table_data = []

    for file_info in files:
        table_data.append(
            {
                "文件名": file_info["name"],
                "类型": file_info["suffix"] or "无后缀",
                "大小": file_info["size"],
                "分类": file_info["category"],
                "原路径": file_info["path"],
            }
        )

    st.dataframe(table_data, use_container_width=True)


def show_statistics(files):
    total_count = len(files)
    documents_count = 0
    images_count = 0
    code_count = 0
    others_count = 0

    for file_info in files:
        if file_info["category"] == "Documents":
            documents_count += 1
        elif file_info["category"] == "Images":
            images_count += 1
        elif file_info["category"] == "Code":
            code_count += 1
        elif file_info["category"] == "Others":
            others_count += 1

    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("总文件数", total_count)
    col2.metric("Documents", documents_count)
    col3.metric("Images", images_count)
    col4.metric("Code", code_count)
    col5.metric("Others", others_count)


def scan_and_classify(folder_path):
    files = scan_files(folder_path)

    for file_info in files:
        file_info["category"] = classify_file(file_info)

    return files


st.set_page_config(page_title="SmartFileAI Lite", page_icon="📁")

st.title("SmartFileAI Lite")
st.subheader("A simple file organizer with a visual interface.")

st.warning("建议先使用测试文件夹，不要直接整理真实下载目录或桌面。")

folder_path = st.text_input("请输入要整理的文件夹路径")

if "files" not in st.session_state:
    st.session_state["files"] = []

if "folder_path" not in st.session_state:
    st.session_state["folder_path"] = ""

if st.button("扫描文件"):
    if not folder_path.strip():
        st.error("请输入文件夹路径。")
    else:
        folder = Path(folder_path)

        if not folder.exists():
            st.error("这个路径不存在，请检查后再试。")
        elif not folder.is_dir():
            st.error("这个路径不是文件夹，请输入一个文件夹路径。")
        else:
            files = scan_and_classify(folder_path)
            st.session_state["files"] = files
            st.session_state["folder_path"] = folder_path

            if files:
                st.success(f"扫描完成，共找到 {len(files)} 个文件。")
            else:
                st.info("没有找到可以整理的文件。")

files = st.session_state["files"]
saved_folder_path = st.session_state["folder_path"]

if files:
    st.divider()
    st.write("扫描结果")
    show_statistics(files)
    show_scan_results(files)

    if st.button("预览整理"):
        st.write("整理预览")
        preview_lines = get_preview_lines(files, saved_folder_path)

        for line in preview_lines:
            st.text(line)

    if st.button("确认整理"):
        organize_files(files, saved_folder_path, dry_run=False)
        st.success("整理完成。请重新扫描查看最新结果。")
