import os
import shutil

folder = os.getcwd()

os.makedirs("Images", exist_ok=True)
os.makedirs("Documents", exist_ok=True)
os.makedirs("Music", exist_ok=True)
os.makedirs("Other", exist_ok=True)

def get_folder(file):
    if file.endswith(".jpg") or file.endswith(".png"):
        return "Images"
    elif file.endswith(".pdf") or file.endswith(".txt"):
        return "Documents"
    elif file.endswith(".mp3"):
        return "Music"
    else:
         return "Other"

files=os.listdir(folder)

for file in files:  
    if os.path.isfile(file) and not file.endswith(".py"):
        destination = get_folder(file)
        shutil.move(file, destination)
        print(file, ">", destination)

print("Done! Files organized.")        