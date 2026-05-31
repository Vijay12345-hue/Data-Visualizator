import tkinter as tk
import stack
import queue
import likedlist

root = tk.Tk()
root.title("Data Structures Visualizer")
root.geometry("400x400")

tk.Label(
    root,
    text="Select Data Structure",
    font=("Arial", 18)
).pack(pady=20)

tk.Button(
    root,
    text="Stack",
    width=20,
    command=stack.open_stack
).pack(pady=10)

tk.Button(
    root,
    text="Queue",
    width=20,
    command=queue.open_queue
).pack(pady=10)

tk.Button(
    root,
    text="Linked List",
    width=20,
    command=likedlist.open_linked_list
).pack(pady=10)

tk.Button(
    root,
    text="Binary Tree",
    width=20
).pack(pady=10)

tk.Button(
    root,
    text="Exit",
    width=20,   
    command=root.destroy
).pack(pady=10)

root.mainloop()
