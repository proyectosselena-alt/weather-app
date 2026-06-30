import os

os.makedirs("TestFolder", exist_ok=True)
print("Folder created!")

files = os.listdir(os.getcwd())
print("Files now:")
for file in files:
    print(" -", file)