import string
import tkinter as tk
from tkinter import messagebox

def caesar_encrypt(message, key):
    result = ""
    for char in message:
        if char.isalpha():
            base = ord('a') if char.islower() else ord('A')
            result += chr((ord(char) - base + key) % 26 + base)
        else:
            result += char
    return result


def caesar_decrypt(message, key):
    return caesar_encrypt(message, -key)


def encrypt_message():
    message = message_entry.get()
    key = key_entry.get()

    if not message or not key.isdigit():
        messagebox.showerror("Error", "Please enter a valid message and numeric key")
        return

    encrypted = caesar_encrypt(message, int(key))
    output_text.delete(0, tk.END)
    output_text.insert(0, encrypted)


def decrypt_message():
    message = message_entry.get()
    key = key_entry.get()

    if not message or not key.isdigit():
        messagebox.showerror("Error", "Please enter a valid message and numeric key")
        return

    decrypted = caesar_decrypt(message, int(key))
    output_text.delete(0, tk.END)
    output_text.insert(0, decrypted)




root = tk.Tk()
root.title("Simphiwe Mthimunye Encryption Tool")
root.geometry("450x300")
root.resizable(False, False)

title = tk.Label(root, text="🔐 Caesar Cipher Tool", font=("Arial", 16, "bold"))
title.pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Message:").grid(row=0, column=0, sticky="w")
message_entry = tk.Entry(frame, width=40)
message_entry.grid(row=0, column=1, pady=5)

tk.Label(frame, text="Key:").grid(row=1, column=0, sticky="w")
key_entry = tk.Entry(frame, width=40)
key_entry.grid(row=1, column=1, pady=5)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

encrypt_btn = tk.Button(button_frame, text="Encrypt", width=15, command=encrypt_message)
encrypt_btn.grid(row=0, column=0, padx=5)

decrypt_btn = tk.Button(button_frame, text="Decrypt", width=15, command=decrypt_message)
decrypt_btn.grid(row=0, column=1, padx=5)

tk.Label(root, text="Output:").pack()
output_text = tk.Entry(root, width=50)
output_text.pack(pady=5)

footer = tk.Label(root, text="Basic Cryptography Project", font=("Arial", 9))
footer.pack(side="bottom", pady=5)

root.mainloop()
