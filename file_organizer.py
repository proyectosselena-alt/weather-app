def get_folder(file):
    if file.endswith (".jpg"):
        return "Images folder"
    elif file.endswith(".pdf"):
        return "Documents folder"
    elif file.endswith(".mp3"):
        return "Music folder"
    else:
        return "Other folder"
    
print(get_folder("photo.jpg"))
print(get_folder("document.pdf"))
print(get_folder("song.mp3"))
print(get_folder("video.mp4"))




def get_folder(file):
    if file.endswith(".jpg"):
        return "Images folder"
    elif file.endswith(".pdf"):
        return "Documents folder"
    elif file.endswith(".mp3"):
        return "Music folder"
    else:
        return "Other folder"
    
files = ["photo.jpg", "document.pdf", "music.mp3", "video.mp4"]

for file in files:
    folder = get_folder(file)
    print(file, "→", folder)

