import tkinter as tk


root = tk.Tk()
root.title("Draggable Window")
root.geometry("300x200")

# Functions to track and move window
def start_move(event):
    root.x = event.x
    root.y = event.y

def move_window(event):
    x = event.x_root - root.x
    y = event.y_root - root.y
    root.geometry(f"+{x}+{y}")

# Bind mouse click & drag events to the whole window
root.bind("<Button-1>", start_move)
root.bind("<B1-Motion>", move_window)

# Example UI element so window isn't empty
tk.Label(root, text="Drag anywhere to move me!").pack(expand=True)

root.mainloop()

