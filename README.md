# SmartFileAI Lite

SmartFileAI Lite is an AI-inspired file organizer.

The current version uses simple rule-based classification by file extension. It does not use a large model API and does not perform real AI classification yet.

## Features

- Scan files in a selected folder
- Read file name, path, suffix, and size
- Classify files by extension
- Create category folders automatically
- Preview changes before moving files
- Move files without overwriting existing files
- Skip files that are already inside category folders
- Provide both command-line and Streamlit web interfaces

## Project Structure

```text
smartfileai-lite/
|-- app.py           # Streamlit web interface
|-- main.py          # Command-line entry point
|-- config.py        # File category rules
|-- scanner.py       # Scan files and collect file information
|-- classifier.py    # Classify files by extension
|-- organizer.py     # Create folders and move files
|-- README.md        # Project documentation
|-- requirements.txt # Project dependencies
`-- .gitignore       # Git ignore rules
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

The first version only adds Streamlit for the web interface.

## Command-Line Usage

```bash
python main.py
```

Then enter the folder path when prompted.

The program will show a dry-run preview first. Only enter `y` if you want to move files.

## Web Usage

```bash
streamlit run app.py
```

The web interface lets you:

- Enter a folder path
- Scan files
- View scan results in a table
- See category statistics
- Preview the target move paths
- Confirm and organize files

## Example

Before organizing:

```text
test_folder/
|-- test.pdf
|-- photo.jpg
|-- music.mp3
|-- demo.py
|-- unknown.xyz
|-- data.csv
`-- notebook.ipynb
```

After organizing:

```text
test_folder/
|-- Documents/
|   |-- test.pdf
|   `-- data.csv
|-- Images/
|   `-- photo.jpg
|-- Audio/
|   `-- music.mp3
|-- Code/
|   |-- demo.py
|   `-- notebook.ipynb
`-- Others/
    `-- unknown.xyz
```

If a target file already exists, SmartFileAI Lite creates a new name such as:

```text
photo_1.jpg
photo_2.jpg
```

## Safety Notes

- Use a test folder first.
- Do not start by organizing your real Downloads folder or Desktop.
- Always check the preview before confirming.

## Future Ideas

- AI smart classification
- Better GUI workflow
- Log records
- Custom configuration file
