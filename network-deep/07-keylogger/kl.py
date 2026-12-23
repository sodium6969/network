# Conceptual "Key Event Logger" - educational only.
# It logs ONLY the keys you type INTO ITS OWN WINDOW, with a timestamp.
# It does NOT run in the background and does NOT capture other apps.
import tkinter as tk
from datetime import datetime

def on_key(event):
    line = f"{datetime.now().strftime('%H:%M:%S')}  key: {event.keysym}\n"
    log.insert(tk.END, line)
    log.see(tk.END)

root = tk.Tk()
root.title("Key Event Logger (concept)")
tk.Label(root, text="Click here and type - keys are logged below:").pack()
log = tk.Text(root, height=15, width=50)
log.pack()
root.bind("<Key>", on_key)
root.mainloop()
