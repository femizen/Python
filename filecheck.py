import csv
from pathlib import Path

file_path = Path("path/to/file.txt")

if file_path.is_file():
    print("File exists!")
    with open(file_path, mode='r', newline='', encoding='utf-8') as file:
       reader = csv.reader(file)
       for row in reader:
           print(row)  # Outputs each row as a list of strings, e.g., ['Name', 'Age']
