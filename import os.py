import os

BASE_FOLDER = "folders"   # your dataset path

def rename_files():
    for folder in os.listdir(BASE_FOLDER):
        folder_path = os.path.join(BASE_FOLDER, folder)

        if not os.path.isdir(folder_path):
            continue

        for file in os.listdir(folder_path):
            old_path = os.path.join(folder_path, file)

            if not os.path.isfile(old_path):
                continue

            name, ext = os.path.splitext(file)

            # 🔥 New name = folder + original name
            new_name = f"{folder}_{name}{ext}"
            new_path = os.path.join(folder_path, new_name)

            os.rename(old_path, new_path)
            print(f"Renamed: {file} → {new_name}")

rename_files()