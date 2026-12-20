import tkinter as tk
from tkinter import ttk, messagebox
import json

# Load elements from the JSON file
def load_elements():
    with open("elements.json", "r") as file:
        data = json.load(file)
    return data

# Display element details in a popup
def show_element_details(element):
    details = f"""
Name: {element['name']}
Symbol: {element['symbol']}
Atomic Number: {element['atomic_number']}
Atomic Mass: {element['atomic_mass']}
Group: {element['group']}
Period: {element['period']}
Category: {element['category']}
Density: {element['density']} g/cm³
Melting Point: {element['melting_point']} °C
Boiling Point: {element['boiling_point']} °C
Discovered By: {element['discovered_by']}
Year Discovered: {element['year_discovered']}
"""
    messagebox.showinfo(f"{element['name']} ({element['symbol']})", details)

# Create the main window
root = tk.Tk()
root.title("Periodic Table Explorer")
root.geometry("1200x600")

frame = ttk.Frame(root)
frame.pack(fill=tk.BOTH, expand=True)

canvas = tk.Canvas(frame)
scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
scrollable_frame = ttk.Frame(canvas)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Load elements
elements = load_elements()

# Category color coding (basic)
category_colors = {
    "Alkali Metal": "lightcoral",
    "Alkaline Earth Metal": "orange",
    "Transition Metal": "gold",
    "Post-transition Metal": "lightgreen",
    "Metalloid": "lightblue",
    "Nonmetal": "white",
    "Halogen": "violet",
    "Noble Gas": "skyblue",
    "Lanthanide": "lightpink",
    "Actinide": "plum",
    "Unknown": "gray"
}

# Create buttons for each element
for i in range(1, 119):
    elem = elements[str(i)]
    color = category_colors.get(elem["category"], "white")
    btn = tk.Button(scrollable_frame, text=f"{elem['symbol']}\n{elem['atomic_number']}", width=10, height=4, bg=color,
                    command=lambda e=elem: show_element_details(e))
    btn.grid(row=(i-1)//18, column=(i-1)%18, padx=2, pady=2)

root.mainloop()
