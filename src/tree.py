from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
print(os.path.abspath('.'))

for root, dirs, files in os.walk(BASE_DIR):
    print(f"root: {root}")
    print(f"Direktori before filtering: {dirs}")
    dirs[:] = [d for d in dirs if not d.startswith('.')]
    print(f"Direktori after filtering: {dirs}")
    for file_name in files:
        print(f"file: {file_name}")