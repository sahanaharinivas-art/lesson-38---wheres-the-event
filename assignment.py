from tkinter import *

root = Tk()
root.title("Length Converter App")
root.geometry("400x400")

def convert():
    inches = float(entry.get())
    cm = inches * 2.54
    result_label.config(text=f"{cm}cm")

label = Label(root, text="Enter length in inches:")
label.pack(pady=10)

entry = Entry(root)
entry.pack(pady=10)

btn = Button(root, text="Convert", command=convert)
btn.pack(pady=10)

result_label = Label(root, text="")
result_label.pack(pady=10)

root.mainloop()
