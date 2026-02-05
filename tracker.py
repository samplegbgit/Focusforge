import tkinter as tk
from storage import load_data, save_data

class TrackerUI:
    def __init__(self, root):
        self.window = tk.Toplevel(root)
        self.window.title("Task Manager")
        self.window.geometry("700x450")

        self.tasks = load_data()["tasks"]

        tk.Label(self.window, text=" Add Study Task",
                 font=("Arial", 18, "bold")).pack(pady=10)

        self.entry = tk.Entry(self.window, width=40, font=("Arial", 14))
        self.entry.pack(pady=5)

        tk.Button(self.window, text="Add Task",
                  font=("Arial", 12),
                  command=self.add_task).pack(pady=8)

        self.listbox = tk.Listbox(self.window, width=60, height=12,
                                 font=("Arial", 12))
        self.listbox.pack(pady=10)

        self.refresh()

        tk.Button(self.window, text="Delete Selected Task",
                  bg="red", fg="white",
                  command=self.delete_task).pack(pady=8)

    def refresh(self):
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            self.listbox.insert(tk.END, "✅ " + task)

    def add_task(self):
        task = self.entry.get()
        if task:
            self.tasks.append(task)
            save_data({"tasks": self.tasks})
            self.entry.delete(0, tk.END)
            self.refresh()

    def delete_task(self):
        selected = self.listbox.curselection()
        if selected:
            self.tasks.pop(selected[0])
            save_data({"tasks": self.tasks})
            self.refresh()
