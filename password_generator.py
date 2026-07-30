import random
import tkinter as tk

root = tk.Tk()

root.title("Password Generator")
root.geometry("400x300")

characters = (
     "abcdefghijklmnopqrstuvwxyz"
     "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
     "0123456789!@#$%^&*()_+-=[]{}|;:,.<>?/~`"
 )

def generate_password():
    try:
        length = int(length_entry.get())
        
        if length <= 0:
            password_label.config(
                text="length must be greater than 0"
            )
            return
        
        password = ""
        
        for _ in range(length):
            password += random.choice(characters)
            
        password_label.config(
            text=password
        )
        
    except ValueError:
        password_label.config(
            text="Please enter a valid length"
        )
        
length_label = tk.Label(
    root,
    text="password length",
    font=("Arial", 14)
)

length_label.pack(pady=(10, 5))

length_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=10
)

length_entry.pack(pady=(10, 5))

password_label = tk.Label(
    root,
    text="Generated Password:",
    font=("Arial", 14),
    width=30,
    relief="sunken",
    bg="white"
)

password_label.pack(pady=20)

generate_button = tk.Button(
    root,
    text="Generate Password",
    font=("Arial", 14),
    command=generate_password
)
generate_button.pack()

root.mainloop() 