import os
import shutil
from similar import sim
from feedback import load_feedback, save_feedback

def move_file(unsort, sort):
    match = sim(unsort, sort)
    feedback = load_feedback()
    moved_files = []

    for file_path, folder_path in match.items():
        name = os.path.basename(file_path)
        destination = os.path.join(folder_path, name)

        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

        if os.path.exists(destination):
            continue
        shutil.move(file_path, destination)
        moved_files.append((name, folder_path))  
    print("\nMoved Files:")


    for i, (name, folder_path) in enumerate(moved_files, 1):
        print(f"{i}) {name} → {folder_path}")
    
    while True:
        choice = input("\nEnter file number to correct (or press Enter to finish): ").strip()

        if not choice:
            break

        if not choice.isdigit():
            print("Invalid input")
            continue

        idx = int(choice) - 1

        if 0 <= idx < len(moved_files):
            filename, old_folder = moved_files[idx]
            folders_list = [f for f in os.listdir(sort) if os.path.isdir(os.path.join(sort, f))]
            print("\nChoose correct folder:")

            for i, folder in enumerate(folders_list, 1):
                print(f"{i}) {folder}")

            folder_choice = input("Enter folder number: ").strip()

            if not folder_choice.isdigit():
                print("Invalid input")
                continue

            f_idx = int(folder_choice) - 1

            if 0 <= f_idx < len(folders_list):
                selected_folder = folders_list[f_idx]
                new_folder = os.path.join(sort, selected_folder)
                old_path = os.path.join(old_folder, filename)
                new_path = os.path.join(new_folder, filename)
                shutil.move(old_path, new_path)
                print(f"Corrected: {filename} → {new_folder}")   
                feedback[filename] = new_folder
                save_feedback(feedback)