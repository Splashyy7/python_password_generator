import tkinter as tk
from tkinter import ttk
import secrets
import string
import random

def avaliar_forca_senha(senha):
    pontuacao = 0
    criterios = {
        "maiuscula": False,
        "numero": False,
        "simbolo": False
    }

    pontuacao += len(senha)

    for char in senha:
        if char in string.ascii_uppercase:
            criterios["maiuscula"] = True
        elif char in string.digits:
            criterios["numero"] = True
        elif char in string.punctuation:
            criterios["simbolo"] = True

    pontuacao += sum(criterios.values()) * 10

    if pontuacao < 25:
        return "Fraca", "red"
    elif pontuacao < 35:
        return "Média", "orange"
    elif pontuacao < 45:
        return "Forte", "blue"
    else:
        return "Muito Forte", "green"


def gerar_senha(tamanho, usar_maiusculas, usar_numeros, usar_simbolos):
    pool_de_caracteres = string.ascii_lowercase
    senha_final_lista = [secrets.choice(string.ascii_lowercase)]

    if usar_maiusculas:
        pool_de_caracteres += string.ascii_uppercase
        senha_final_lista.append(secrets.choice(string.ascii_uppercase))
    if usar_numeros:
        pool_de_caracteres += string.digits
        senha_final_lista.append(secrets.choice(string.digits))
    if usar_simbolos:
        pool_de_caracteres += string.punctuation
        senha_final_lista.append(secrets.choice(string.punctuation))

    caracteres_restantes = tamanho - len(senha_final_lista)
    if caracteres_restantes > 0:
        for _ in range(caracteres_restantes):
            senha_final_lista.append(secrets.choice(pool_de_caracteres))

    random.shuffle(senha_final_lista)
    return "".join(senha_final_lista)


def handle_gerar_senha():
    try:
        tamanho = int(tamanho_var.get())
        if tamanho < 8:
            resultado_var.set("Tamanho mínimo: 8")
            forca_label.config(text="")
            return

        maiusculas = maiusculas_var.get()
        numeros = numeros_var.get()
        simbolos = simbolos_var.get()

        senha = gerar_senha(tamanho, maiusculas, numeros, simbolos)
        resultado_var.set(senha)

        forca, cor = avaliar_forca_senha(senha)
        forca_label.config(text=f"Força: {forca}", foreground=cor)


    except (ValueError, TypeError):
        resultado_var.set("Tamanho inválido!")
        forca_label.config(text="")


def copiar_senha():
    senha_gerada = resultado_var.get()
    if senha_gerada and "Tamanho" not in senha_gerada:
        janela.clipboard_clear()
        janela.clipboard_append(senha_gerada)
        botao_copiar.config(text="Copiado!")
        janela.after(1500, lambda: botao_copiar.config(text="Copiar"))

def on_slider_move(value):
    tamanho_var.set(str(int(float(value))))


janela = tk.Tk()
janela.title("Gerador de Senhas Seguras v1.1")
janela.geometry("400x380")
janela.resizable(False, False)

frame = ttk.Frame(janela, padding="20")
frame.pack(fill="both", expand=True)

tamanho_var = tk.IntVar(value=16)

maiusculas_var = tk.BooleanVar(value=True)
numeros_var = tk.BooleanVar(value=True)
simbolos_var = tk.BooleanVar(value=True)
resultado_var = tk.StringVar()

titulo_label = ttk.Label(frame, text="Configurações da Senha", font=("Arial", 14, "bold"))

tamanho_frame = ttk.Frame(frame)
tamanho_label = ttk.Label(tamanho_frame, text="Comprimento da Senha:")
tamanho_entry = ttk.Entry(tamanho_frame, textvariable=tamanho_var, width=5)

tamanho_slider = ttk.Scale(
    frame,
    from_=8,
    to=64,
    orient="horizontal",
    variable=tamanho_var,
    command=on_slider_move
)

maiusculas_check = ttk.Checkbutton(frame, text="Incluir Letras Maiúsculas", variable=maiusculas_var)
numeros_check = ttk.Checkbutton(frame, text="Incluir Números", variable=numeros_var)
simbolos_check = ttk.Checkbutton(frame, text="Incluir Símbolos", variable=simbolos_var)

botao_gerar = ttk.Button(frame, text="Gerar Senha", command=handle_gerar_senha)

resultado_frame = ttk.Frame(frame)
resultado_entry = ttk.Entry(resultado_frame, textvariable=resultado_var, state="readonly", font=("Courier", 12))
botao_copiar = ttk.Button(resultado_frame, text="Copiar", command=copiar_senha)

forca_label = ttk.Label(frame, text="", font=("Arial", 10, "bold"))

titulo_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))

tamanho_label.pack(side="left")
tamanho_entry.pack(side="left", padx=5)
tamanho_frame.grid(row=1, column=0, columnspan=2, sticky="w")

tamanho_slider.grid(row=2, column=0, columnspan=2, sticky="ew", pady=5)

maiusculas_check.grid(row=3, column=0, columnspan=2, sticky="w", pady=2)
numeros_check.grid(row=4, column=0, columnspan=2, sticky="w", pady=2)
simbolos_check.grid(row=5, column=0, columnspan=2, sticky="w", pady=2)

botao_gerar.grid(row=6, column=0, columnspan=2, pady=20)

forca_label.grid(row=7, column=0, columnspan=2, sticky="w", pady=(0, 5))

resultado_entry.pack(side="left", fill="x", expand=True)
botao_copiar.pack(side="left", padx=5)
resultado_frame.grid(row=8, column=0, columnspan=2, sticky="ew")

frame.grid_columnconfigure(0, weight=1)

janela.mainloop()