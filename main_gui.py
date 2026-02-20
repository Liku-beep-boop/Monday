import os
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from compressor import *
from config import load_limits, save_limits

OUTPUT = "output"
os.makedirs(OUTPUT, exist_ok=True)

LIMITES_MB = load_limits()

IMAGE_EXT = {"jpg","jpeg","png","gif","bmp","webp"}
VIDEO_EXT = {"mp4","avi","mov","mkv","wmv","webm","mpeg","3gp"}
AUDIO_EXT = {"mp3","wav","aac","ogg","flac","wma"}

def seleccionar():
    files = filedialog.askopenfilenames()
    lista.delete(0, tk.END)
    for f in files:
        lista.insert(tk.END, f)

def abrir_carpeta():
    subprocess.Popen(f'explorer "{os.path.abspath(OUTPUT)}"')

def abrir_configuracion():
    global LIMITES_MB

    win = tk.Toplevel(root)
    win.title("Settings")
    entries = {}

    for i, (ext, val) in enumerate(LIMITES_MB.items()):
        tk.Label(win, text=f".{ext} (MB)").grid(row=i, column=0, sticky="w")
        e = tk.Entry(win, width=10)
        e.insert(0, str(val))
        e.grid(row=i, column=1)
        entries[ext] = e

    def guardar():
        global LIMITES_MB
        try:
            LIMITES_MB = {k: float(v.get()) for k,v in entries.items()}
        except ValueError:
            messagebox.showerror("Error", "Invalid values")
            return
        save_limits(LIMITES_MB)
        win.destroy()

    tk.Button(win, text="Save", command=guardar).grid(columnspan=2, pady=10)

def comprimir():
    archivos = lista.get(0, tk.END)
    progress["maximum"] = len(archivos)
    progress["value"] = 0

    for idx, path in enumerate(archivos, 1):
        ext = path.split(".")[-1].lower()
        if ext not in LIMITES_MB:
            continue

        dst = os.path.join(OUTPUT, os.path.basename(path))
        max_mb = LIMITES_MB[ext]

        if ext in IMAGE_EXT:
            compress_image(path, dst, max_mb)
        elif ext in VIDEO_EXT:
            compress_video(path, dst, max_mb)
        elif ext in AUDIO_EXT:
            compress_audio(path, dst, max_mb)
        elif ext == "pdf":
            compress_pdf(path, dst, max_mb, dividir_pdf.get())

        progress["value"] = idx
        root.update_idletasks()

    messagebox.showinfo("Done", "Process finished")

root = tk.Tk()
root.title("Lunes")

tk.Button(root, text="Select files", command=seleccionar).pack(pady=5)
tk.Button(root, text="Settings", command=abrir_configuracion).pack(pady=5)

dividir_pdf = tk.BooleanVar()
tk.Checkbutton(root, text="Split PDF if needed", variable=dividir_pdf).pack()

lista = tk.Listbox(root, width=80)
lista.pack(pady=5)

progress = ttk.Progressbar(root, length=400)
progress.pack(pady=5)

tk.Button(root, text="Compress", command=comprimir).pack(pady=5)
tk.Button(root, text="Open output folder", command=abrir_carpeta).pack(pady=5)

root.mainloop()