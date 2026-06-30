try:
    file = open("missing.txt", "r")
    print(file.read())
except FileNotFoundError:
    print("Oops! File not found.")
finally:
    print("Script finished.")
