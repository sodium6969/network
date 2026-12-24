import tkinter as tk
from datetime import datetime

def on_key(event):
    line = f"{datetime.now().strftime('%H:%M:%S')}  key: {event.keysym}\n"
    log.insert(tk.END, line)
    log.see(tk.END)
    with open("keylog.txt", "a") as f:
        f.write(line)

root = tk.Tk()
root.title("Key Event Logger (concept)")
tk.Label(root, text="Click here and type - keys are logged and saved:").pack()
log = tk.Text(root, height=15, width=55)
log.pack()
root.bind("<Key>", on_key)
root.mainloop()
