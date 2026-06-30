import tkinter as tk

window = tk.Tk()
window.title("My First App")
window.geometry("300x200")

label = tk.Label(window, text="Hello, Radu!", font=("Arial", 16))
label.pack(pady=20)

button = tk.Button(window, text="Click me!", command=lambda: label.config(text="You clicked it!"))
button.pack()

window.mainloop()

