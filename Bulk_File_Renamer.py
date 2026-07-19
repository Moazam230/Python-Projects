import os
import tkinter as tk
from tkinter import filedialog, simpledialog, messagebox

def bulk_rename():
    root = tk.Tk()
    root.withdraw()

    # Select folder
    folder_path = filedialog.askdirectory(
        title="Select Folder Containing Files"
    )

    if not folder_path:
        return

    # Ask for naming format
    base_name = simpledialog.askstring(
        "File Name Format",
        "Enter the base file name:\nExample: Assignment"
    )

    if not base_name:
        messagebox.showwarning("Warning", "No filename format provided!")
        return

    # Get only files (ignore folders)
    files = [
        f for f in os.listdir(folder_path)
        if os.path.isfile(os.path.join(folder_path, f))
    ]

    files.sort()

    renamed_count = 0

    for index, filename in enumerate(files, start=1):
        old_path = os.path.join(folder_path, filename)

        _, extension = os.path.splitext(filename)

        new_name = f"{base_name}_{index}{extension}"
        new_path = os.path.join(folder_path, new_name)

        os.rename(old_path, new_path)
        renamed_count += 1

    messagebox.showinfo(
        "Completed",
        f"{renamed_count} files renamed successfully!"
    )

if __name__ == "__main__":
    bulk_rename()