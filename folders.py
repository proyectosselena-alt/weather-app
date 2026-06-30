import os 
current_folder = os.getcwd()
print("I am working in:", current_folder)

files = os.listdir(current_folder)
print("Files in the folder:")
for file in files:
    print(" -", file)