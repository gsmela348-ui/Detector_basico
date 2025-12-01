import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

def calcular_bpm(intervalos):
    promedio = sum(intervalos) / len(intervalos)
    bpm = 60 / promedio
    return round(bpm, 2)

def graficar_ritmo(intervalos):
    latidos = list(range(1, len(intervalos) + 1))

    plt.plot(latidos, intervalos, marker="o")
    plt.title("Variación de intervalos entre latidos")
    plt.xlabel("Número de latido")
    plt.ylabel("Intervalo (segundos)")
    plt.grid()
    plt.show()

def procesar_datos():
    try:
        tiempos = entrada_tiempos.get()
        lista = [float(t) for t in tiempos.split(",")]

        bpm = calcular_bpm(lista)
        etiqueta_resultado.config(text=f"Ritmo cardiaco aproximado: {bpm} BPM")

        graficar_ritmo(lista)

    except:
        messagebox.showerror("Error", "Ingresa números separados por comas.\nEjemplo: 0.82, 0.85, 0.80")

# Ventana
ventana = tk.Tk()
ventana.title("Detector Básico de Ritmo Cardiaco")
ventana.geometry("500x350")

tk.Label(ventana, text="Detector Básico de Ritmo Cardiaco", font=("Arial", 16)).pack(pady=10)
tk.Label(ventana, text="Intervalos entre latidos (segundos), separados por comas:").pack(pady=5)

entrada_tiempos = tk.Entry(ventana, width=60)
entrada_tiempos.pack(pady=5)

tk.Button(ventana, text="Calcular BPM", command=procesar_datos).pack(pady=20)

etiqueta_resultado = tk.Label(ventana, text="", font=("Arial", 14))
etiqueta_resultado.pack(pady=10)

ventana.mainloop()
