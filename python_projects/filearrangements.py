import os
import shutil

# 1. Tell Python which folder to clean up
# For Windows, use double backslashes like "C:\\Users\\YourName\\Downloads"
path = input("Enter the full path of the folder to organize: ")

# 2. Get a list of all files in that folder
files = os.listdir(path)

# 3. Go through every file one by one
for file in files:
    # Get the name and the extension (like .png or .txt)
    filename, extension = os.path.splitext(file)
    
    # Clean up the extension name (remove the dot and make it lowercase)
    extension = extension[1:].lower()

    # If the file has no extension (like a folder), skip it
    if extension == "":
        continue

    # 4. Create a new folder for this extension if it doesn't exist
    if not os.path.exists(path + "/" + extension):
        os.makedirs(path + "/" + extension)

    # 5. Move the file into the new folder
    shutil.move(path + "/" + file, path + "/" + extension + "/" + file)

print("All files have been organized!")
