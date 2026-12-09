# Python-Projects

A growing collection of small Python utilities built while learning and practicing core concepts. Each script is a single file you can run on its own.

## Scripts

| Script | What it does |
|---|---|
| [`Bulk_File_Renamer.py`](Bulk_File_Renamer.py) | Renames every file in a folder to `<name>_1`, `<name>_2`, … while keeping each file's extension. |
| [`Extract files-folders.py`](Extract%20files-folders.py) | Scans a folder and saves its full file and folder structure as a text tree. |

## Requirements

- Python 3.8 or newer
- `tkinter`, which ships with the standard Python installer on Windows and macOS. On Debian or Ubuntu, install it with `sudo apt install python3-tk`.

No third-party packages are needed.

## Usage

Clone the repository and run a script with Python:

```bash
git clone https://github.com/Moazam230/Python-Projects.git
cd Python-Projects
python Bulk_File_Renamer.py
```

### Bulk File Renamer

```bash
python Bulk_File_Renamer.py
```

1. Pick the folder that holds the files.
2. Type a base name, for example `Assignment`.
3. The files are sorted by name and renamed in that order to `Assignment_1.pdf`, `Assignment_2.docx`, and so on.

Sub-folders are left alone. Files are renamed in place and there is no undo, so try it on a copy of the folder first.

### Folder Tree Generator

```bash
python "Extract files-folders.py"
```

1. Pick the folder to scan.
2. Choose where to save the output `.txt` file.

The script writes the tree to that file and also prints it in the terminal:

```text
C:/Projects/demo
├── docs
│   └── notes.txt
├── main.py
└── README.md
```

## License

Released under the [Mozilla Public License 2.0](LICENSE).
