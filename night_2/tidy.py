from pathlib import Path

folder = Path("messy")

for file in sorted(folder.glob("coffee_*")):
    new_name =f"night_{file.name}"
    file.rename(folder / new_name)

for file in sorted(folder.iterdir()):
    print(file.name)
