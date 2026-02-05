import tkinter as tk
from tracker import TrackerUI
from report import ReportUI

class PlannerUI:
    def __init__(self, root):
        self.root = root

        title = tk.Label(root, text="FocusForge Study Planner",
                         font=("Arial", 22, "bold"))
        title.pack(pady=15)

        btn1 = tk.Button(root, text="Task Manager",
                         font=("Arial", 14),
                         width=25,
                         command=self.open_tracker)
        btn1.pack(pady=10)

        btn2 = tk.Button(root, text="Productivity Report",
                         font=("Arial", 14),
                         width=25,
                         command=self.open_report)
        btn2.pack(pady=10)

    def open_tracker(self):
        TrackerUI(self.root)

    def open_report(self):
        ReportUI(self.root)
