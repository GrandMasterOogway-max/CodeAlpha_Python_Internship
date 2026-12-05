import os
import shutil

# Folder to scan and folder to move the images into
source_folder = r"D:\Internship Code Alpha\Python prog\Task_3_Task_Automation\source_folder"
destination_folder = r"D:\Internship Code Alpha\Python prog\Task_3_Task_Automation\jpg_images"

# Create the destination folder if it doesn't exist
os.makedirs(destination_folder, exist_ok=True)

moved_count = 0

# Go through every file in the source folder
for filename in os.listdir(source_folder):
    # Check the extension (case-insensitive, so .JPG also works)
    if filename.lower().endswith(".jpg"):
        source_path = os.path.join(source_folder, filename)
        destination_path = os.path.join(destination_folder, filename)

        # Avoid overwriting a file that already has the same name
        if os.path.exists(destination_path):
            name, ext = os.path.splitext(filename)
            destination_path = os.path.join(destination_folder, f"{name}_copy{ext}")

        shutil.move(source_path, destination_path)
        print(f"Moved: {filename}")
        moved_count += 1

if moved_count == 0:
    print("No .jpg files found.")
else:
    print(f"\nDone! Moved {moved_count} file(s) to '{destination_folder}'.")