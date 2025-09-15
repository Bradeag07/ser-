import math
import tkinter as tk
from tkinter import ttk, messagebox

def calcular():
    try:
        modo = modo_var.get()
        # Modo 1: Dois lados conhecidos
        if modo == "2 lados":
            a = entrada_lado1.get()
            b = entrada_lado2.get()
            if not a or not b:
                raise ValueError("Preencha ambos os lados conhecidos")
            a = float(a)
            b = float(b)
            if a <= 0 or b <= 0:
                raise ValueError("Os lados devem ser positivos.")
            # Calcula hipotenusa usando Pitágoras
            c = math.hypot(a, b)
            # Usa funções trigonométricas para ângulos
            ang_a = math.degrees(math.asin(a / c))
            ang_b = math.degrees(math.acos(a / c))
            ang_c = 90.0
            mostrar_resultado(a, b, c, ang_a, ang_b, ang_c)
        # Modo 2: Lado e Ângulo conhecidos
        elif modo == "Lado + Ângulo":
            lado = entrada_lado1.get()
            angulo = entrada_lado2.get()
            if not lado or not angulo:
                raise ValueError("Preencha o lado e o ângulo")
            lado = float(lado)
            angulo = float(angulo)
            if lado <= 0:
                raise ValueError("O lado deve ser positivo.")
            if angulo <= 0 or angulo >= 90:
                raise ValueError("O ângulo deve ser maior que 0° e menor que 90°.")
            rad = math.radians(angulo)
            # Hipotenusa pode ser lado/sin(ângulo) ou lado/cos(ângulo)
            hipo = lado / math.sin(rad)
            adj = hipo * math.cos(rad)
            outro_angulo = 90.0 - angulo
            mostrar_resultado(lado, adj, hipo, angulo, outro_angulo, 90.0)
        else:
            raise ValueError("Modo inválido.")
    except Exception as e:
        messagebox.showerror("Erro", str(e))

def mostrar_resultado(l1, l2, l3, ang1, ang2, ang3):
    resultado['text'] = (
        f"--- Lados ---\n"
        f"Lado 1: {l1:.3f}\n"
        f"Lado 2: {l2:.3f}\n"
        f"Hipotenusa: {l3:.3f}\n\n"
        f"--- Ângulos ---\n"
        f"Ângulo A: {ang1:.2f}°\n"
        f"Ângulo B: {ang2:.2f}°\n"
        f"Ângulo reto: {ang3:.2f}°"
    )

def alternar_campos(*args):
    if modo_var.get() == "2 lados":
        label_lado1['text'] = "Lado 1:"
        label_lado2['text'] = "Lado 2:"
        entrada_lado1.delete(0, tk.END)
        entrada_lado2.delete(0, tk.END)
    else:
        label_lado1['text'] = "Lado conhecido:"
        label_lado2['text'] = "Ângulo (°):"
        entrada_lado1.delete(0, tk.END)
        entrada_lado2.delete(0, tk.END)

root = tk.Tk()
root.title("Triângulo Retângulo - Cálculo de Lados e Ângulos")

modo_var = tk.StringVar(value="2 lados")
modo_var.trace_add('write', alternar_campos)

frame = ttk.Frame(root, padding=20)
frame.grid()

label_modo = ttk.Label(frame, text="Modo de cálculo:")
label_modo.grid(row=0, column=0, sticky="W")

cb_modo = ttk.Combobox(frame, textvariable=modo_var, state="readonly", values=["2 lados", "Lado + Ângulo"], width=15)
cb_modo.grid(row=0, column=1, sticky="W")

label_lado1 = ttk.Label(frame, text="Lado 1:")
label_lado1.grid(row=1, column=0, sticky="W")
entrada_lado1 = ttk.Entry(frame, width=15)
entrada_lado1.grid(row=1, column=1, sticky="W")

label_lado2 = ttk.Label(frame, text="Lado 2:")
label_lado2.grid(row=2, column=0, sticky="W")
entrada_lado2 = ttk.Entry(frame, width=15)
entrada_lado2.grid(row=2, column=1, sticky="W")

botao_calc = ttk.Button(frame, text="Calcular", command=calcular)
botao_calc.grid(row=3, column=0, columnspan=2, pady=10)

resultado = ttk.Label(frame, text="", font=("Arial", 10), foreground="blue", justify="left")
resultado.grid(row=4, column=0, columnspan=2, sticky="W")

root.mainloop()
