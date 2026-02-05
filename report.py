import tkinter as tk
from storage import load_data

class ReportUI:
    def __init__(self, root):
        self.window = tk.Toplevel(root)
        self.window.title("Productivity Report")
        self.window.geometry("600x400")

        data = load_data()
        tasks = data["tasks"]

        tk.Label(self.window, text=" Weekly Productivity Report",
                 font=("Arial", 18, "bold")).pack(pady=15)

        total = len(tasks)

        tk.Label(self.window,
                 text=f"Total Tasks Planned: {total}",
                 font=("Arial", 14)).pack(pady=10)

        if total == 0:
            tk.Label(self.window,
                     text="No tasks yet. Start planning!",
                     fg="gray",
                     font=("Arial", 13)).pack(pady=20)
        else:
            tk.Label(self.window,
                     text="You're doing great! Keep going",
                     fg="green",
                     font=("Arial", 13)).pack(pady=20)
