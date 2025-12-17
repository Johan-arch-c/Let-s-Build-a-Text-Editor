import tkinter as tk
from tkinter import messagebox

def calculate_interest():
    try:
        p = float(principal_entry.get())
        t = float(time_entry.get())
        r = float(rate_entry.get())

        simple_interest = (p * t * r) / 100

        compound_interest = p * ((1 + r / 100) ** t) - p

        si_result.config(text=f"Simple Interest: {simple_interest:.2f}")
        ci_result.config(text=f"Compound Interest: {compound_interest:.2f}")

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values")

root = tk.Tk()
root.title("Interest Calculator App")
root.geometry("350x300")

heading = tk.Label(root, text="Interest Calculator", font=("Arial", 16, "bold"))
heading.pack(pady=10)

tk.Label(root, text="Principal Amount").pack()
principal_entry = tk.Entry(root)
principal_entry.pack()

tk.Label(root, text="Time Period (years)").pack()
time_entry = tk.Entry(root)
time_entry.pack()

tk.Label(root, text="Rate of Interest (%)").pack()
rate_entry = tk.Entry(root)
rate_entry.pack()

tk.Button(root, text="Calculate", command=calculate_interest).pack(pady=10)

si_result = tk.Label(root, text="Simple Interest: ")
si_result.pack()

ci_result = tk.Label(root, text="Compound Interest: ")
ci_result.pack()

root.mainloop()
