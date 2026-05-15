import os
import shutil

SOURCE = "folders"        # your main folder (with subfolders)
DEST = "unsorted"         # destination folder

def move_pdfs():
    if not os.path.exists(DEST):
        os.makedirs(DEST)

    for root, dirs, files in os.walk(SOURCE):
        for file in files:
            if file.lower().endswith(".pdf"):
                src_path = os.path.join(root, file)
                dest_path = os.path.join(DEST, file)

                # 🔥 Handle duplicate names
                count = 1
                base, ext = os.path.splitext(file)

                while os.path.exists(dest_path):
                    new_name = f"{base}_{count}{ext}"
                    dest_path = os.path.join(DEST, new_name)
                    count += 1

                shutil.move(src_path, dest_path)
                print(f"Moved: {file}")

move_pdfs()