from pathlib import Path
# import shutil

BASE_DIR = Path(__file__).resolve().parent.parent / "example_shutil"


BASE_DIR.mkdir(parents=True, exist_ok=True)

dic_e01 = BASE_DIR / "dic_ex01"
dic_ex01 = dic_e01 / "dic_ex001"

dic_e01.mkdir(parents=True, exist_ok=True)
dic_ex01.mkdir(parents=True, exist_ok=True)


with open(dic_e01 / "__init__.py", 'w') as file:
    file.write("This is a package dic_e01")


for filename in ('readme.md', 'main.py', 'config.json',  'data.sqlite'):
    with open(dic_ex01 / filename , 'w') as stream:
        stream.write(f"new update by admin: {filename}")


        
