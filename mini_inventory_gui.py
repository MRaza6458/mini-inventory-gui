# Import modules
import tkinter as tk
from tkinter import messagebox

# Create main window
main_window = tk.Tk()
main_window.title("Mini Inventory GUI")
main_window.geometry('450x400')

# Add equipment
def add_equipment():
    equipment = equipment_entry.get().strip()
# Check if entry is empty
    if equipment == '':
        messagebox.showerror("Error","Please enter your equipment")
        return
# Add equipment to listbox
    equipment_listbox.insert(tk.END, equipment)
# Update number of entries
    count = equipment_listbox.size()
    count_label.config(text = 'Number of entries: {}'.format(count))
# Clear entry field
    equipment_entry.delete(0, tk.END)

# Quit application
def quit_application():
    main_window.destroy()

# Create a frame
form_frame = tk.Frame(main_window)
form_frame.pack(pady = 15)

# Equipment name label
equipment_label = tk.Label(form_frame, text = 'Equipment name:')
equipment_label.grid(row = 0, column = 0, padx = 5, pady = 5)

# Equipment name entry
equipment_entry = tk.Entry(form_frame, width = 25)
equipment_entry.grid(row = 0, column = 1, padx = 5, pady = 5)

# Add button
add_button = tk.Button(form_frame, text = "Add", command = add_equipment)
add_button.grid(row = 1, column = 1, pady = 10)

# Frame for listbox
list_frame = tk.Frame(main_window)
list_frame.pack(pady = 10)

# Listbox
equipment_listbox = tk.Listbox(list_frame, width = 40, height = 10)
equipment_listbox.pack(side = tk.LEFT)

# Scrollbar
scrollbar = tk.Scrollbar(list_frame, orient = tk.VERTICAL,
                         command = equipment_listbox.yview)
scrollbar.pack(side = tk.RIGHT, fill = tk.Y)

# Connecting scrollbar to listbox
equipment_listbox.config(yscrollcommand = scrollbar.set)

# Label for number of entries
count_label = tk.Label(main_window, text = 'Number of entries: 0')
count_label.pack(pady = 10)

# Quit button
quit_button = tk.Button(main_window, text = "Quit",
                        command = quit_application)
quit_button.pack(pady = 10)

main_window.mainloop()