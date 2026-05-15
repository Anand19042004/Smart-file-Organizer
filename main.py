import os
from move import move_file
from search import build_index, search_file

FOLDERS = "folders"
UNSORTED = "unsorted"

def main():

    a = input("\nWelcome!\nWhat do you want to do:\n1) Sort files\n2) Search files\nEnter input: ")

    if a == '1':
        move_file(UNSORTED, FOLDERS)
        print("\nOrganized")
        check_accuracy(FOLDERS)

    elif a == '2':
        index = build_index(FOLDERS)
        query = input("\nEnter your query(or quit): ").strip()

        while True:
            if query.lower() == 'quit':
                print("\nExiting Search")
                break

            results = search_file(query, index)

            if not results:
                print("\nNo matches found")
                query = input("\nEnter your query(or quit): ").strip()

            if results:
                print("\nFiles found:")
                for i, (path, _) in enumerate(results, 1):
                    print(f"{i}) {path}")
                    
                choice = input("\nEnter file number to open (or press Enter search to search again or quit): ").strip()
                    
                if choice.isdigit():
                    idx = int(choice) - 1
                    if 0 <= idx < len(results):
                        os.startfile(results[idx][0])
                elif choice == 'quit':
                    print("Ending")
                    break
            if choice == 'search':
                query = input("\nEnter your query(or quit): ").strip()

def check_accuracy(sorted_folder):
    correct = 0
    total = 0

    for folder in os.listdir(sorted_folder):
        folder_path = os.path.join(sorted_folder, folder)

        for file in os.listdir(folder_path):
            total += 1

            if file.startswith(folder):
                correct += 1

    print(f"Correct: {correct}\nTotal: {total}\nAccuracy: {correct}/{total} = {correct/total:.2%}")

if __name__ == "__main__":
    main()
    
    
    
    
    
    
    