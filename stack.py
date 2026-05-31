import tkinter as tk
from tkinter import messagebox

def open_stack():
    stack = []
    STACK_LIMIT = 8

    def draw_stack():
        canvas.delete("all")
        x1, y1 = 100, 350
        x2, y2 = 200, 300
        for value in stack:
            canvas.create_rectangle(x1, y1, x2, y2, fill="lightblue")
            canvas.create_text((x1+x2)//2, (y1+y2)//2, text=value)
            y1 -= 50
            y2 -= 50

    def push():
        if len(stack) == STACK_LIMIT:
            messagebox.showerror("Overflow", "Stack Overflow!")
            return
        value = entry.get()
        if value:
            stack.append(value)
            entry.delete(0, tk.END)
            draw_stack()

    def pop():
        if not stack:
            messagebox.showerror("Underflow", "Stack Underflow!")
            return
        stack.pop()
        draw_stack()

    window = tk.Toplevel()
    window.title("Stack Visualizer")
    window.geometry("600x500")

    frame = tk.Frame(window)
    frame.pack(side=tk.LEFT, padx=20)

    tk.Label(frame, text="Stack Operations", font=("Arial", 16)).pack(pady=10)

    entry = tk.Entry(frame)
    entry.pack(pady=5)

    tk.Button(frame, text="PUSH", command=push).pack(pady=5)
    tk.Button(frame, text="POP", command=pop).pack(pady=5)

    canvas = tk.Canvas(window, width=300, height=400, bg="white")
    canvas.pack(side=tk.RIGHT, padx=20)
