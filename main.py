import tkinter as tk
from planner import PlannerUI

app = tk.Tk()
app.title("FocusForge - Smart Study Planner")
app.geometry("900x550")

PlannerUI(app)

app.mainloop()
