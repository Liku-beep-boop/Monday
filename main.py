import os, tkinter as tk
import subprocess
from tkinter import filedialog, messagebox
from compressor import *
from limits import LIMITES_MB
from tkinter import ttk

OUTPUT = "output"
os.makedirs(OUTPUT, exist_ok=True)

def abrir_carpeta():
    ruta = os.path.abspath(OUTPUT)
    subprocess.Popen(f'explorer "{ruta}"')

def seleccionar():
    files = filedialog.askopenfilenames()
    lista.delete(0, tk.END)
    for f in files:
        lista.insert(tk.END, f)

def comprimir():
    archivos = lista.get(0, tk.END)
    total = len(archivos)
    progress["value"] = 0
    progress["maximum"] = total

    for idx, i in enumerate(archivos, start=1):
        ext = i.split(".")[-1].lower()
        if ext not in LIMITES_MB:
            progress["value"] = idx
            root.update_idletasks()
            continue

        dst = os.path.join(OUTPUT, os.path.basename(i))
        max_mb = LIMITES_MB[ext]

        if ext in ["jpg","jpeg","png","webp","bmp","gif"]:
            compress_image(i, dst, max_mb)
        elif ext in ["mp4","avi","mov","mkv","wmv","webm","mpeg","3gp"]:
            compress_video(i, dst, max_mb)
        elif ext in ["mp3","wav","aac","ogg","flac","wma"]:
            compress_audio(i, dst, max_mb)
        elif ext == "pdf":
            compress_pdf(i, dst, max_mb, dividir_pdf.get())

        progress["value"] = idx
        root.update_idletasks()

    messagebox.showinfo("Listo", "Proceso finalizado")


root = tk.Tk()
root.title("Compresor de Archivos")
root.geometry("500x400")

dividir_pdf = tk.BooleanVar(value=False)




tk.Button(root, text="Seleccionar archivos", command=seleccionar).pack(pady=10)
lista = tk.Listbox(root, width=70)
lista.pack(pady=10)
tk.Checkbutton(
    root,
    text="Si el PDF excede el límite, dividir en partes de hasta 10 MB",
    variable=dividir_pdf
).pack(pady=5)
progress = ttk.Progressbar(root, orient="horizontal", length=400, mode="determinate")
progress.pack(pady=10)
tk.Button(root, text="Comprimir", command=comprimir).pack(pady=20)
tk.Button(root, text="Abrir carpeta de destino", command=abrir_carpeta).pack(pady=5)

root.mainloop()
