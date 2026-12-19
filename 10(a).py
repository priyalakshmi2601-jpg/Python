import tkinter as tk
import random

price = 100.0

def update_price():
    global price
    price += random.uniform(-2, 2)
    label.config(text="Stock Price: ₹" + str(round(price, 2)))
    root.after(2000, update_price)

root = tk.Tk()
root.title("Stock Price Display")

label = tk.Label(root, text="Stock Price: ₹100.0", font=("Arial", 16))
label.pack(padx=20, pady=20)

tk.Button(root, text="Start", command=update_price).pack()

root.mainloop()
