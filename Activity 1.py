import tkinter as tk
from tkinter import ttk

def check_password_strength(*args):
    password = password_var.get()
    length = len(password)
    
    if length == 0:
        strength_label.config(text="Enter a password...", foreground="gray")
        return

    if length <= 5:
        strength_text = "Weak"
        strength_color = "red"
    elif 6 <= length <= 8:
        strength_text = "Medium"
        strength_color = "#D4AF37"
    elif 9 <= length <= 12:
        strength_text = "Strong"
        strength_color = "light green"
    else:
        strength_text = "Very Strong"
        strength_color = "dark green"
        
    strength_label.config(
        text=f"Strength: {strength_text} (Length: {length})", 
        foreground="white", 
        background=strength_color
    )

root = tk.Tk()
root.title("Length Converter App")
root.geometry("400x400")
root.configure(bg="#F0F4F8")

title_label = tk.Label(
    root, 
    text="Password & Length Utility", 
    font=("Arial", 16, "bold"), 
    bg="#2C3E50", 
    fg="white", 
    pady=10
)
title_label.pack(fill="x", pady=(0, 20))

frame = tk.Frame(root, bg="#F0F4F8")
frame.pack(padx=20, pady=10, fill="both", expand=True)

instruction_label = tk.Label(
    frame, 
    text="Enter a password to test its strength:", 
    font=("Arial", 11), 
    bg="#F0F4F8", 
    fg="#333333"
)
instruction_label.pack(anchor="w", pady=(0, 5))

password_var = tk.StringVar()
password_var.trace_add("write", check_password_strength)

password_entry = tk.Entry