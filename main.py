from organizer import organize_folder

def main():
    print("=== Smart File Organizer ===")

    folder = input("Enter the folder path: ")

    organize_folder(folder)

if __name__ == "__main__":
    main()