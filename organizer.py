import os
import shutil
import json
from datetime import datetime

SOURCE_FOLDER = os.path.expanduser("~/Downloads")
RULES_FILE = "rules.json"
LOG_FILE = "logs.txt"

# Load rules from JSON
def load_rules():
    with open(RULES_FILE, "r") as file:
        return json.load(file)

# Detect category
def get_category(file_name, rules):
    for category, extensions in rules.items():
        for ext in extensions:
            if file_name.lower().endswith(ext):
                return category
    return "Others"

# Log actions
def log_action(message):
    with open(LOG_FILE, "a") as log:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log.write(f"[{timestamp}] {message}\n")

# Main function
def organize_files(dry_run=False):
    rules = load_rules()

    if not os.path.exists(SOURCE_FOLDER):
        print("Folder does not exist:", SOURCE_FOLDER)
        return

    for file in os.listdir(SOURCE_FOLDER):
        file_path = os.path.join(SOURCE_FOLDER, file)

        if os.path.isfile(file_path):
            category = get_category(file, rules)
            target_folder = os.path.join(SOURCE_FOLDER, category)
            target_path = os.path.join(target_folder, file)

            # Create folder if needed
            os.makedirs(target_folder, exist_ok=True)

            if dry_run:
                print(f"[DRY RUN] Would move: {file} -> {category}")
                log_action(f"DRY RUN: {file} -> {category}")
            else:
                shutil.move(file_path, target_path)
                print(f"Moved: {file} -> {category}")
                log_action(f"Moved: {file} -> {category}")

def run_organizer(dry_run=False):
    organize_files(dry_run)

# Run program
if __name__ == "__main__":
    print("Starting Smart File Organizer")

    mode = input("Dry run mode? (y/n): ").lower()

    if mode == "y":
        organize_files(dry_run=True)
    else:
        organize_files(dry_run=False)

    print("Done.")
