from tkinter import *

# Create the main window
root = Tk()
root.title("TEXT REVERSER")
root.geometry("400x250")
root.resizable(False, False)

# Title label
title_label = Label(root, text="Enter text to reverse", font=("Arial", 14, "bold"))
title_label.pack(pady=10)

# Input entry
input_entry = Entry(root, width=40, font=("Arial", 12))
input_entry.pack(pady=5)

# Output label
output_label = Label(root, text="", font=("Arial", 12, "bold"), fg="green")
output_label.pack(pady=10)

# Function to reverse text
def reverse_text():
    text = input_entry.get()
    reversed_text = text[::-1]
    output_label.config(text="REVERSED TEXT: " + reversed_text)

# Reverse button
reverse_button = Button(root, text="Reverse Text", command=reverse_text, font=("Arial", 12), bg="lightblue")
reverse_button.pack(pady=10)

# Run the application
root.mainloop()
