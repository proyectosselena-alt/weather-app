names = ["Radu", "Maria", "Alex", "John"]

file = open("output.txt", "w")
for name in names:
    file.write("Hello, " + name + "\n")
file.close()

print("File saved!")