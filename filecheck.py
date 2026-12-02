from pathlib import Path

file_path = Path("path/to/file.txt")

if file_path.is_file():
    print("File exists!")
