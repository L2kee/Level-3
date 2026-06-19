import os
import shutil

# Change this to test first (start with a safe folder)
SOURCE_FOLDER = os.path.expanduser("~/Downloads")

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".mov", ".avi"],
    "Music": [".mp3", ".wav"],
}

def get_category(file_name):
    for category, extensions in FILE_TYPES.items():
        for ext in extensions:
            if file_name.lower().endswith(ext):
                return category
    return "Others"

def organize_files():
    if not os.path.exists(SOURCE_FOLDER):
        print("Folder does not exist:", SOURCE_FOLDER)
        return

    for file in os.listdir(SOURCE_FOLDER):
        file_path = os.path.join(SOURCE_FOLDER, file)

        if os.path.isfile(file_path):
            category = get_category(file)

            target_folder = os.path.join(SOURCE_FOLDER, category)

            # Create folder if it doesn't exist
            os.makedirs(target_folder, exist_ok=True)

            # Move file
            shutil.move(file_path, os.path.join(target_folder, file))

            print(f"Moved: {file} → {category}")

if __name__ == "__main__":
    organize_files()
    print("Organization complete.")
