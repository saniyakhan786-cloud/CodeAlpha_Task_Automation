
import os
import shutil

# Folder to organize
folder_path = input("Enter folder path: ")

if not os.path.isdir(folder_path):
    print("Folder not found!")
else:
    file_types = {
        "Images": [".jpg", ".jpeg", ".png"],
        "Documents": [".pdf", ".docx", ".txt"],
        "Videos": [".mp4", ".mkv"],
        "Music": [".mp3", ".wav"]
    }

    for folder in file_types:
        os.makedirs(os.path.join(folder_path, folder), exist_ok=True)

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if not os.path.isfile(file_path):
            continue

        extension = os.path.splitext(file)[1].lower()

        for folder, extensions in file_types.items():
            if extension in extensions:
                destination = os.path.join(folder_path, folder, file)

                shutil.move(file_path, destination)
                print(file, "moved to", folder)
                break

    print("\nFile organization completed!")
