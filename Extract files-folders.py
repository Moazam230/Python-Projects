#This python code was written by "Muhammad Moazam Shabbir"
#For Contact:legalservice8001@gmail.com
import os
import tkinter as tk
from tkinter import filedialog

# -------------------------------
# Unicode Tree Generator Function
# -------------------------------
def generate_tree(root_path, prefix=""):
    entries = sorted(os.listdir(root_path))
    entries_count = len(entries)

    for i, entry in enumerate(entries):
        full_path = os.path.join(root_path, entry)
        connector = "└── " if i == entries_count - 1 else "├── "

        yield prefix + connector + entry

        if os.path.isdir(full_path):
            extension = "    " if i == entries_count - 1 else "│   "
            yield from generate_tree(full_path, prefix + extension)


# -------------------------------
# GUI File Selection + Save-As
# -------------------------------
root = tk.Tk()
root.withdraw()  # Hide Tkinter window

# Ask user to select folder
folder_path = filedialog.askdirectory(title="Select the folder you want to scan")
if not folder_path:
    print("❌ No folder selected. Exiting...")
    exit()

print("📁 Selected Folder:", folder_path)

# Ask user where to save the output file
save_path = filedialog.asksaveasfilename(
    title="Save Folder Tree Output",
    defaultextension=".txt",
    filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
)

if not save_path:
    print("❌ No save location chosen. Exiting...")
    exit()

print("💾 Saving output to:", save_path)

# -------------------------------
# Generate and Write Tree
# -------------------------------
with open(save_path, "w", encoding="utf-8") as f:
    f.write(folder_path + "\n")
    for line in generate_tree(folder_path):
        f.write(line + "\n")
        print(line)

print("\n✅ Completed! Folder tree saved successfully.")
