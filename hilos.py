import tkinter as tk
from tkinter.scrolledtext import ScrolledText
import threading
import time
import urllib.request

# URLs seguras
URLS = [
    "https://httpbin.org/delay/2",
    "https://httpbin.org/delay/2",
    "https://httpbin.org/delay/2",
    "https://httpbin.org/delay/2",
]


# ---------- Función de descarga ----------
def descargar(url, log):
    inicio = time.time()

    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as response:
        response.read()

    fin = time.time()
    log(f"Descargado {url} en {round(fin-inicio,2)} s\n")


# ---------- SIN HILOS ----------
def ejecutar_sin_hilos():
    inicio = time.time()
    log("Ejecutando SIN hilos...\n")

    for url in URLS:
        descargar(url, log)

    fin = time.time()
    log(f"\nTiempo total SIN hilos: {round(fin-inicio,2)} s\n\n")


# ---------- CON HILOS ----------
def ejecutar_con_hilos():
    inicio = time.time()
    log("Ejecutando CON hilos...\n")

    threads = []

    for url in URLS:
        t = threading.Thread(target=descargar, args=(url, log))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    fin = time.time()
    log(f"\nTiempo total CON hilos: {round(fin-inicio,2)} s\n\n")


# ---------- Helpers GUI ----------
def log(texto):
    output.insert(tk.END, texto)
    output.see(tk.END)
    root.update_idletasks()


def run_sin_hilos():
    threading.Thread(target=ejecutar_sin_hilos).start()


def run_con_hilos():
    threading.Thread(target=ejecutar_con_hilos).start()


# ---------- GUI ----------
root = tk.Tk()
root.title("Comparación de Hilos en Python")
root.geometry("600x400")

frame = tk.Frame(root)
frame.pack(pady=10)

btn1 = tk.Button(frame, text="Ejecutar SIN hilos", command=run_sin_hilos)
btn1.grid(row=0, column=0, padx=10)

btn2 = tk.Button(frame, text="Ejecutar CON hilos", command=run_con_hilos)
btn2.grid(row=0, column=1, padx=10)

output = ScrolledText(root, height=18)
output.pack(fill="both", expand=True, padx=10, pady=10)

root.mainloop()