import tkinter as tk
from tkinter import ttk
import secrets
import string
import random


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
    for _ in range(caracteres_restantes):
        senha_final_lista.append(secrets.choice(pool_de_caracteres))

    random.shuffle(senha_final_lista)
    return "".join(senha_final_lista)


def handle_gerar_senha():
    try:
        tamanho = int(tamanho_var.get())
        if tamanho < 8:
            resultado_var.set("Tamanho mínimo: 8")
            return

        maiusculas = maiusculas_var.get()
        numeros = numeros_var.get()
        simbolos = simbolos_var.get()

        senha = gerar_senha(tamanho, maiusculas, numeros, simbolos)

        resultado_var.set(senha)

    except ValueError:
        resultado_var.set("Tamanho inválido!")


def copiar_senha():
    senha_gerada = resultado_var.get()
    if senha_gerada and "Tamanho" not in senha_gerada:
        janela.clipboard_clear()
        janela.clipboard_append(senha_gerada)
        botao_copiar.config(text="Copiado!")
        janela.after(1500, lambda: botao_copiar.config(text="Copiar"))


janela = tk.Tk()
janela.title("Gerador de Senhas Seguras")
janela.geometry("400x300")
janela.resizable(False, False)

frame = ttk.Frame(janela, padding="20")
frame.pack(fill="both", expand=True)

tamanho_var = tk.StringVar(value="16")
maiusculas_var = tk.BooleanVar(value=True)
numeros_var = tk.BooleanVar(value=True)
simbolos_var = tk.BooleanVar(value=True)
resultado_var = tk.StringVar()

titulo_label = ttk.Label(frame, text="Configurações da Senha", font=("Arial", 14, "bold"))

tamanho_label = ttk.Label(frame, text="Comprimento da Senha:")
tamanho_entry = ttk.Entry(frame, textvariable=tamanho_var, width=5)

maiusculas_check = ttk.Checkbutton(frame, text="Incluir Letras Maiúsculas", variable=maiusculas_var)
numeros_check = ttk.Checkbutton(frame, text="Incluir Números", variable=numeros_var)
simbolos_check = ttk.Checkbutton(frame, text="Incluir Símbolos", variable=simbolos_var)

botao_gerar = ttk.Button(frame, text="Gerar Senha", command=handle_gerar_senha)

resultado_entry = ttk.Entry(frame, textvariable=resultado_var, state="readonly", font=("Courier", 12))
botao_copiar = ttk.Button(frame, text="Copiar", command=copiar_senha)

titulo_label.grid(row=0, column=0, columnspan=2, pady=10)

tamanho_label.grid(row=1, column=0, sticky="w", pady=5)
tamanho_entry.grid(row=1, column=1, sticky="w", pady=5)

maiusculas_check.grid(row=2, column=0, columnspan=2, sticky="w", pady=2)
numeros_check.grid(row=3, column=0, columnspan=2, sticky="w", pady=2)
simbolos_check.grid(row=4, column=0, columnspan=2, sticky="w", pady=2)

botao_gerar.grid(row=5, column=0, columnspan=2, pady=20)

resultado_entry.grid(row=6, column=0, sticky="ew", pady=5)
botao_copiar.grid(row=6, column=1, sticky="w", padx=5)

frame.grid_columnconfigure(0, weight=1)

janela.mainloop()