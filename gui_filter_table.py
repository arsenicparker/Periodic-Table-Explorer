import tkinter as tk
from tkinter import ttk, messagebox
import json

# Load elements from the JSON file
def load_elements():
    with open("elements.json", "r") as file:
        data = json.load(file)
    return data

# Display element details in a popup with filter
def show_element_details(element):
    popup = tk.Toplevel()
    popup.title(f"{element['name']} ({element['symbol']})")
    popup.geometry("350x400")

    frame = ttk.Frame(popup)
    frame.pack(fill="both", expand=True)

    canvas = tk.Canvas(frame)
    v_scroll = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
    scrollable_frame = ttk.Frame(canvas)

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=v_scroll.set)

    canvas.pack(side="left", fill="both", expand=True)
    v_scroll.pack(side="right", fill="y")

    fields = [
        "name", "symbol", "atomic_number", "atomic_mass", "group", "period",
        "category", "density", "melting_point", "boiling_point",
        "discovered_by", "year_discovered"
    ]

    check_vars = {}
    for field in fields:
        var = tk.BooleanVar(value=True)
        check_vars[field] = var
        chk = ttk.Checkbutton(scrollable_frame, text=field.replace('_', ' ').capitalize(), variable=var)
        chk.pack(anchor="w", padx=10)

    def toggle_all(select=True):
        for var in check_vars.values():
            var.set(select)

    ttk.Button(scrollable_frame, text="Select All", command=lambda: toggle_all(True)).pack(pady=(10, 0))
    ttk.Button(scrollable_frame, text="Deselect All", command=lambda: toggle_all(False)).pack()

    def show_info():
        info_popup = tk.Toplevel(popup)
        info_popup.title(f"{element['name']} – Selected Info")
        info_popup.geometry("350x400")

        info_frame = ttk.Frame(info_popup)
        info_frame.pack(fill="both", expand=True)

        info_canvas = tk.Canvas(info_frame)
        info_scrollbar = ttk.Scrollbar(info_frame, orient="vertical", command=info_canvas.yview)
        info_inner = ttk.Frame(info_canvas)

        info_inner.bind(
            "<Configure>",
            lambda e: info_canvas.configure(scrollregion=info_canvas.bbox("all"))
        )

        info_canvas.create_window((0, 0), window=info_inner, anchor="nw")
        info_canvas.configure(yscrollcommand=info_scrollbar.set)

        info_canvas.pack(side="left", fill="both", expand=True)
        info_scrollbar.pack(side="right", fill="y")

        for field, var in check_vars.items():
            if var.get():
                value = element.get(field, "N/A")
                label = f"{field.replace('_', ' ').capitalize()}: {value}"
                ttk.Label(info_inner, text=label).pack(anchor="w", padx=10, pady=2)

    ttk.Button(scrollable_frame, text="Show Info", command=show_info).pack(pady=10)

# Load elements
elements = load_elements()

# Main window
root = tk.Tk()
root.title("Periodic Table Explorer")
root.geometry("1200x700")

# Light/dark mode toggle
theme = {"mode": "light"}
bg_colors = {"light": "white", "dark": "#2e2e2e"}
fg_colors = {"light": "black", "dark": "white"}

def apply_theme():
    root.configure(bg=bg_colors[theme["mode"]])
    for widget in root.winfo_children():
        if isinstance(widget, tk.Frame) or isinstance(widget, tk.LabelFrame):
            widget.configure(bg=bg_colors[theme["mode"]])
        elif isinstance(widget, tk.Label):
            widget.configure(bg=bg_colors[theme["mode"]], fg=fg_colors[theme["mode"]])

def toggle_theme():
    theme["mode"] = "dark" if theme["mode"] == "light" else "light"
    apply_theme()

theme_button = ttk.Button(root, text="🌗 Toggle Light/Dark Mode", command=toggle_theme)
theme_button.pack(pady=10)

# Search bar
search_frame = ttk.Frame(root)
search_frame.pack(pady=5)

ttk.Label(search_frame, text="Search (Name or Symbol):").pack(side="left", padx=5)
search_var = tk.StringVar()
search_entry = ttk.Entry(search_frame, textvariable=search_var)
search_entry.pack(side="left", padx=5)

# Frame for canvas
main_frame = ttk.Frame(root)
main_frame.pack(fill=tk.BOTH, expand=True)

canvas = tk.Canvas(main_frame)
scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
scrollable_frame = ttk.Frame(canvas)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Category color coding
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

# Buttons
element_buttons = []
for i in range(1, 119):
    elem = elements[str(i)]
    color = category_colors.get(elem["category"], "white")
    btn = tk.Button(scrollable_frame, text=f"{elem['symbol']}\n{elem['atomic_number']}", width=10, height=4,
                    bg=color, command=lambda e=elem: show_element_details(e))
    btn.grid(row=(i - 1) // 18, column=(i - 1) % 18, padx=2, pady=2)
    element_buttons.append(btn)

# Search function
def search_element():
    query = search_var.get().strip().lower()
    if not query:
        return
    for i in range(1, 119):
        elem = elements[str(i)]
        if elem['name'].lower() == query or elem['symbol'].lower() == query:
            row = (i - 1) // 18
            y = row * 100  # estimate vertical scroll position
            canvas.yview_moveto(y / 2000)
            btn = element_buttons[i - 1]
            original_color = btn.cget("bg")
            btn.config(bg="yellow")
            root.after(1000, lambda b=btn, c=original_color: b.config(bg=c))
            return
    messagebox.showinfo("Not Found", f"No element found for '{query}'.")

ttk.Button(search_frame, text="Search", command=search_element).pack(side="left", padx=5)

apply_theme()
root.mainloop()
