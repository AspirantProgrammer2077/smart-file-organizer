import os
import shutil
from config import FILE_CATEGORIES

def get_category(extension):
    extension = extension.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
        
    return "Others"

def organize_folder(folder_path):
    if not os.path.exists(folder_path):
        print("Folder does not exist.")
        return

    items = os.listdir(folder_path)

    summary = {
        "Documents": 0,
        "Images": 0,
        "Videos": 0,
        "Music": 0,
        "Archives": 0,
        "Others": 0
    }

    for item in items:
        item_path = os.path.join(folder_path, item)

        if not os.path.isfile(item_path):
            continue
        _, extension = os.path.splitext(item)

        category = get_category(extension)

        destination_folder = os.path.join(folder_path, category)

        os.makedirs(destination_folder, exist_ok=True)

        destination_path = os.path.join(destination_folder, item)

        shutil.move(item_path, destination_path)

        summary[category] += 1

        print(f"Moved {item} -> {category}")

    total = sum(summary.values())

    print("\n==== Summary ====\n")
    for category, count in summary.items():
        print(f"{category}: {count}")

    print(f"\nTotal Files: {total}")

    





