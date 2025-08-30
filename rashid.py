import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

categories = {
    "Work": 25,
    "Sleep": 25,
    "Balance": 25,
    "Novelty": 15,
    "Stress": 10
}

def update_pie():
    labels = list(categories.keys())
    sizes = list(categories.values())

    fig, ax = plt.subplots(figsize=(5, 5))  # Larger pie area
    wedges, texts, autotexts = ax.pie(
        sizes,
        labels=labels,
        autopct='%1.1f%%',
        startangle=90
    )
    ax.axis("equal")  # Equal aspect ratio makes it a circle

    # Clear old pie and draw new one
    for widget in pie_frame.winfo_children():
        widget.destroy()

    canvas = FigureCanvasTkAgg(fig, master=pie_frame)
    canvas.draw()
    canvas.get_tk_widget().pack()

def update_value(cat, val):
    categories[cat] = int(val)
    update_pie()

root = tk.Tk()
root.title("Brain Balance Model")

main_frame = tk.Frame(root)
main_frame.pack(side=tk.LEFT, padx=10, pady=10)

pie_frame = tk.Frame(root)
pie_frame.pack(side=tk.RIGHT, padx=10, pady=10)

for i, (cat, val) in enumerate(categories.items()):
    label = tk.Label(main_frame, text=f"{cat}: {val}%")
    label.grid(row=i, column=0, sticky="w")

    slider = ttk.Scale(
        main_frame,
        from_=0,
        to=100,
        orient="horizontal",
        value=val,
        command=lambda v, c=cat, l=label: (l.config(text=f"{c}: {int(float(v))}%"), update_value(c, v))
    )
    slider.grid(row=i, column=1, padx=5, pady=5)

update_pie()

root.mainloop()
