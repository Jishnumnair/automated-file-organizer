import os
import shutil
from datetime import datetime


FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z"]
}


def organize_by_type(folder_path):
    for file in os.listdir(folder_path):

        file_path = os.path.join(folder_path, file)

        if not os.path.isfile(file_path):
            continue

        extension = os.path.splitext(file)[1].lower()

        moved = False

        for category, extensions in FILE_TYPES.items():

            if extension in extensions:

                destination = os.path.join(folder_path, category)

                os.makedirs(destination, exist_ok=True)

                shutil.move(
                    file_path,
                    os.path.join(destination, file)
                )

                print(f"Moved {file} -> {category}")

                moved = True
                break

        if not moved:

            destination = os.path.join(folder_path, "Others")

            os.makedirs(destination, exist_ok=True)

            shutil.move(
                file_path,
                os.path.join(destination, file)
            )

            print(f"Moved {file} -> Others")


def organize_by_date(folder_path):

    for file in os.listdir(folder_path):

        file_path = os.path.join(folder_path, file)

        if not os.path.isfile(file_path):
            continue

        timestamp = os.path.getmtime(file_path)

        file_date = datetime.fromtimestamp(timestamp)

        year = str(file_date.year)
        month = file_date.strftime("%B")

        destination = os.path.join(folder_path, year, month)

        os.makedirs(destination, exist_ok=True)

        shutil.move(
            file_path,
            os.path.join(destination, file)
        )

        print(f"Moved {file} -> {year}/{month}")


def main():

    print("=" * 50)
    print("AUTOMATED FILE ORGANIZER")
    print("=" * 50)

    folder = input("Enter folder path: ").strip()

    if not os.path.exists(folder):
        print("Folder does not exist.")
        return

    print("\n1. Organize by File Type")
    print("2. Organize by Date")

    choice = input("Choose option (1 or 2): ")

    if choice == "1":
        organize_by_type(folder)

    elif choice == "2":
        organize_by_date(folder)

    else:
        print("Invalid option.")

    print("\nOrganization Complete.")


if __name__ == "__main__":
    main()