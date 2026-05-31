import tkinter as tk
from tkinter import messagebox

def open_queue():
    queue = []
    QUEUE_LIMIT = 8

    # Draw queue on canvas
    def draw_queue():
        canvas.delete("all")
        x1, y1 = 50, 150
        box_width = 60
        box_height = 50

        for value in queue:
            canvas.create_rectangle(
                x1, y1,
                x1 + box_width, y1 + box_height,
                fill="lightgreen"
            )
            canvas.create_text(
                x1 + box_width // 2,
                y1 + box_height // 2,
                text=value,
                font=("Arial", 12)
            )
            x1 += box_width + 10

        if queue:
            canvas.create_text(50, 120, text="FRONT", font=("Arial", 10))
            canvas.create_text(
                50 + (len(queue)-1)*(box_width+10),
                220,
                text="REAR",
                font=("Arial", 10)
            )


    def enqueue():
        if len(queue) == QUEUE_LIMIT:
            messagebox.showerror("Overflow", "Queue Overflow!")
            return

        value = entry.get()
        if value == "":
            return

        queue.append(value)
        entry.delete(0, tk.END)
        draw_queue()

    def dequeue():
        if not queue:
            messagebox.showerror("Underflow", "Queue Underflow!")
            return

        queue.pop(0)
        draw_queue()

   
    window = tk.Toplevel()
    window.title("Queue Visualizer")
    window.geometry("700x400")

 
    frame = tk.Frame(window)
    frame.pack(side=tk.LEFT, padx=20)

    tk.Label(frame, text="Queue Operations", font=("Arial", 16)).pack(pady=10)

    entry = tk.Entry(frame, font=("Arial", 12))
    entry.pack(pady=5)

    tk.Button(frame, text="ENQUEUE", width=12, command=enqueue).pack(pady=5)
    tk.Button(frame, text="DEQUEUE", width=12, command=dequeue).pack(pady=5)


    canvas = tk.Canvas(window, width=450, height=300, bg="white")
    canvas.pack(side=tk.RIGHT, padx=20)
