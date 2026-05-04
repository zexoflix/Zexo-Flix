import tkinter as tk
import random

def show_result():
    choice = option.get()

    if choice == "Big/Small":
        try:
            num = int(entry.get())
        except:
            result_label.config(text="❌ Enter Number!", fg="#ff4444")
            return

        if num >= 500:
            result_label.config(text="🔥 BIG", fg="#ff8800")
        else:
            result_label.config(text="❄️ SMALL", fg="#00ccff")

    elif choice == "Color":
        color = random.choice(["RED", "GREEN"])
        if color == "RED":
            result_label.config(text="🔴 RED", fg="#ff3333")
        else:
            result_label.config(text="🟢 GREEN", fg="#00ff99")

    elif choice == "Number":
        nums = random.sample(range(0, 10), 5)
        result_label.config(text=" ".join(map(str, nums)), fg="#ffffff")


# Window
root = tk.Tk()
root.title("ZEXO FLIX")
root.geometry("450x380")
root.config(bg="#0a0a0a")

# Title (Glow style)
tk.Label(root, text="⚡ ZEXO FLIX ⚡",
         fg="#00ffff", bg="#0a0a0a",
         font=("Arial", 24, "bold")).pack(pady=15)

# Option
option = tk.StringVar(value="Big/Small")

tk.Label(root, text="Select Mode",
         fg="#aaaaaa", bg="#0a0a0a",
         font=("Arial", 12)).pack()

for text, val in [("🔥 Big / Small", "Big/Small"),
                  ("🎨 Color", "Color"),
                  ("🎲  Numbers", "Number")]:
    tk.Radiobutton(root, text=text, variable=option, value=val,
                   bg="#0a0a0a", fg="#ffffff",
                   selectcolor="#111111",
                   activebackground="#0a0a0a",
                   font=("Arial", 11)).pack(anchor="w", padx=120)

# Entry
entry = tk.Entry(root, font=("Arial", 14),
                 justify="center",
                 bg="#111111", fg="#00ffcc",
                 insertbackground="white")
entry.pack(pady=15)

# Button
btn = tk.Button(root, text="⚡ GET RESULT ⚡",
                command=show_result,
                bg="#00ff99", fg="black",
                activebackground="#00cc77",
                font=("Arial", 12, "bold"),
                relief="flat", padx=10, pady=5)
btn.pack(pady=10)

# Result Box
result_label = tk.Label(root, text="",
                        fg="white", bg="#0a0a0a",
                        font=("Arial", 18, "bold"))
result_label.pack(pady=20)

root.mainloop()