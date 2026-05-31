import tkinter as tk
from tkinter import messagebox

def open_linked_list():

    menu = tk.Toplevel()
    menu.title("Linked List Types")
    menu.geometry("400x400")

    tk.Label(menu, text="Select Linked List Type",
             font=("Arial", 16)).pack(pady=20)

    tk.Button(menu, text="Singly Linked List",
              width=25, command=lambda: linked_list_window("singly")).pack(pady=5)

    tk.Button(menu, text="Doubly Linked List",
              width=25, command=lambda: linked_list_window("doubly")).pack(pady=5)

    tk.Button(menu, text="Circular Singly Linked List",
              width=25, command=lambda: linked_list_window("circular_singly")).pack(pady=5)

    tk.Button(menu, text="Circular Doubly Linked List",
              width=25, command=lambda: linked_list_window("circular_doubly")).pack(pady=5)

    def linked_list_window(list_type):

        data = []

        win = tk.Toplevel()
        win.title(list_type.replace("_", " ").title())
        win.geometry("800x400")

       
        def insert():
            value = entry.get()
            if value == "":
                return
            data.append(value)
            entry.delete(0, tk.END)
            draw()

        def delete():
            value = entry.get()
            if value == "":
                return
            if value in data:
                data.remove(value)
                entry.delete(0, tk.END)
                draw()
            else:
                messagebox.showinfo("Not Found", f"'{value}' is not in the list")

        def draw():
            canvas.delete("all")
            x, y = 50, 150
            box_w, box_h = 60, 40

            for i, val in enumerate(data):
             
                canvas.create_rectangle(x, y, x+box_w, y+box_h, fill="lightblue")
                canvas.create_text(x+box_w//2, y+box_h//2, text=val)


                if i < len(data)-1:
                    canvas.create_line(x+box_w, y+box_h//2,
                                       x+box_w+30, y+box_h//2,
                                       arrow=tk.LAST)

                if "doubly" in list_type and i > 0:
                    canvas.create_line(x, y+box_h//2,
                                       x-30, y+box_h//2,
                                       arrow=tk.LAST)

                x += 100

            if "circular" in list_type and len(data) > 1:
                canvas.create_line(
                    x-40, y+box_h,
                    50, y+box_h,
                    arrow=tk.LAST
                )

        frame = tk.Frame(win)
        frame.pack(side=tk.TOP, pady=10)

        tk.Label(frame, text="Insert Value").pack(side=tk.LEFT)
        entry = tk.Entry(frame, width=10)
        entry.pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="INSERT", command=insert).pack(side=tk.LEFT)
        tk.Button(frame, text="DELETE", command=delete).pack(side=tk.LEFT, padx=5)

 
        canvas = tk.Canvas(win, width=750, height=250, bg="white")
        canvas.pack(pady=20)
