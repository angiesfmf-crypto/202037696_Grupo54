import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime

# ==========================================
# CONFIGURACION PRINCIPAL
# ==========================================

root = tk.Tk()
root.title("Proyecto Integrador - Lenguajes Interpretados")
root.state("zoomed")

COLOR_FONDO = "#0f172a"
COLOR_MENU = "#1e293b"
COLOR_BOTON = "#2563eb"
COLOR_TEXTO = "white"

root.configure(bg=COLOR_FONDO)

# ==========================================
# FUNCIONES GENERALES
# ==========================================

def limpiar_contenido():
    for widget in contenido.winfo_children():
        widget.destroy()


def escribir_terminal(texto):
    terminal.config(state="normal")
    terminal.insert(tk.END, texto + "\n")
    terminal.see(tk.END)
    terminal.config(state="disabled")


def limpiar_terminal():
    terminal.config(state="normal")
    terminal.delete("1.0", tk.END)
    terminal.config(state="disabled")


def actualizar_hora():
    ahora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    etiqueta_hora.config(text=ahora)
    root.after(1000, actualizar_hora)

# ==========================================
# PANTALLA INICIO
# ==========================================

def mostrar_inicio():

    limpiar_contenido()

    titulo = tk.Label(
        contenido,
        text="PROYECTO INTEGRADOR\nLENGUAJES INTERPRETADOS",
        font=("Segoe UI", 28, "bold"),
        bg=COLOR_FONDO,
        fg="#38bdf8"
    )

    titulo.pack(pady=30)

    info = """
GRUPO 54

Integrantes

• Angie Katherine Eraso Eraso
• Julio Andres Armas Pino
• Jhon Mauricio Morales Ruales

Bienvenido al proyecto integrador.

Utilice el menú lateral para navegar
entre las tareas desarrolladas.
"""

    tk.Label(
        contenido,
        text=info,
        font=("Segoe UI", 16),
        justify="left",
        bg=COLOR_FONDO,
        fg="white"
    ).pack()

# ==========================================
# TAREA 2
# ==========================================

def mostrar_tarea2():

    limpiar_contenido()

    tk.Label(
        contenido,
        text="TAREA 2",
        font=("Segoe UI", 24, "bold"),
        bg=COLOR_FONDO,
        fg="#22c55e"
    ).pack(pady=20)

    tk.Label(
        contenido,
        text="DOSIFICACION DE PRESION EN RED DE GAS NATURAL",
        font=("Segoe UI", 14),
        bg=COLOR_FONDO,
        fg="white"
    ).pack()

    tk.Button(
        contenido,
        text="Ejecutar Angie",
        command=ejecutar_tarea2_angie,
        bg="#16a34a",
        fg="white",
        width=25
    ).pack(pady=10)

    tk.Button(
        contenido,
        text="Ejecutar Julio",
        command=ejecutar_tarea2_julio,
        bg="#64748b",
        fg="white",
        width=25
    ).pack(pady=5)

    tk.Button(
        contenido,
        text="Ejecutar Jhon",
        command=ejecutar_tarea2_jhon,
        bg="#64748b",
        fg="white",
        width=25
    ).pack(pady=5)

# ==========================================
# TAREA 3
# ==========================================

def mostrar_tarea3():

    limpiar_contenido()

    tk.Label(
        contenido,
        text="TAREA 3",
        font=("Segoe UI", 24, "bold"),
        bg=COLOR_FONDO,
        fg="#f59e0b"
    ).pack(pady=20)

    tk.Button(
        contenido,
        text="Ejecutar Angie",
        command=ejecutar_tarea3_angie,
        bg="#d97706",
        fg="white",
        width=25
    ).pack(pady=10)

    tk.Button(
        contenido,
        text="Ejecutar Julio",
        command=ejecutar_tarea3_julio,
        bg="#64748b",
        fg="white",
        width=25
    ).pack(pady=5)

    tk.Button(
        contenido,
        text="Ejecutar Jhon",
        command=ejecutar_tarea3_jhon,
        bg="#64748b",
        fg="white",
        width=25
    ).pack(pady=5)

# ==========================================
# TAREA 4
# ==========================================

def mostrar_tarea4():

    limpiar_contenido()

    tk.Label(
        contenido,
        text="TAREA 4",
        font=("Segoe UI", 24, "bold"),
        bg=COLOR_FONDO,
        fg="#ef4444"
    ).pack(pady=20)

    tk.Button(
        contenido,
        text="Ejecutar Angie",
        command=ejecutar_tarea4_angie,
        bg="#dc2626",
        fg="white",
        width=25
    ).pack(pady=10)

    tk.Button(
        contenido,
        text="Ejecutar Julio",
        command=ejecutar_tarea4_julio,
        bg="#64748b",
        fg="white",
        width=25
    ).pack(pady=5)

    tk.Button(
        contenido,
        text="Ejecutar Jhon",
        command=ejecutar_tarea4_jhon,
        bg="#64748b",
        fg="white",
        width=25
    ).pack(pady=5)

# ==========================================
# CREDITOS
# ==========================================

def mostrar_creditos():

    limpiar_contenido()

    texto = """
UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA

CURSO:
Lenguajes Interpretados

GRUPO 54

Integrantes:
Angie Katherine Eraso Eraso
Julio Andres Armas Pino
Jhon Mauricio Morales Ruales
"""

    tk.Label(
        contenido,
        text=texto,
        font=("Segoe UI", 16),
        bg=COLOR_FONDO,
        fg="white"
    ).pack(pady=50)

# ==========================================
# EJECUCIONES
# ==========================================

def ejecutar_tarea2_angie():

    limpiar_terminal()

    escribir_terminal("=== TAREA 2 ===")
    escribir_terminal("ANGIE KATHERINE ERASO ERASO")
    escribir_terminal("")
    escribir_terminal("PEGAR CODIGO DE ANGIE AQUI")


def ejecutar_tarea2_julio():

    limpiar_terminal()

    escribir_terminal("TAREA 2 - JULIO")
    escribir_terminal("PENDIENTE DE INTEGRACION")


def ejecutar_tarea2_jhon():

    limpiar_terminal()

    escribir_terminal("TAREA 2 - JHON")
    escribir_terminal("PENDIENTE DE INTEGRACION")


def ejecutar_tarea3_angie():

    limpiar_terminal()

    escribir_terminal("=== TAREA 3 ===")
    escribir_terminal("ANGIE KATHERINE ERASO ERASO")
    escribir_terminal("")
    escribir_terminal("PEGAR CODIGO DE ANGIE AQUI")


def ejecutar_tarea3_julio():

    limpiar_terminal()

    escribir_terminal("TAREA 3 - JULIO")
    escribir_terminal("PENDIENTE DE INTEGRACION")


def ejecutar_tarea3_jhon():

    limpiar_terminal()

    escribir_terminal("TAREA 3 - JHON")
    escribir_terminal("PENDIENTE DE INTEGRACION")


def ejecutar_tarea4_angie():

    limpiar_terminal()

    escribir_terminal("=== TAREA 4 ===")
    escribir_terminal("ANGIE KATHERINE ERASO ERASO")
    escribir_terminal("")
    escribir_terminal("PEGAR CODIGO DE ANGIE AQUI")


def ejecutar_tarea4_julio():

    limpiar_terminal()

    escribir_terminal("TAREA 4 - JULIO")
    escribir_terminal("PENDIENTE DE INTEGRACION")


def ejecutar_tarea4_jhon():

    limpiar_terminal()

    escribir_terminal("TAREA 4 - JHON")
    escribir_terminal("PENDIENTE DE INTEGRACION")

# ==========================================
# MENU LATERAL
# ==========================================

menu = tk.Frame(root, bg=COLOR_MENU, width=250)
menu.pack(side="left", fill="y")

etiqueta_hora = tk.Label(
    menu,
    text="",
    bg=COLOR_MENU,
    fg="white",
    font=("Segoe UI", 11)
)

etiqueta_hora.pack(pady=10)

tk.Button(menu,text="🏠 Inicio",command=mostrar_inicio).pack(fill="x", padx=10, pady=5)
tk.Button(menu,text="📚 Tarea 2",command=mostrar_tarea2).pack(fill="x", padx=10, pady=5)
tk.Button(menu,text="📖 Tarea 3",command=mostrar_tarea3).pack(fill="x", padx=10, pady=5)
tk.Button(menu,text="🚀 Tarea 4",command=mostrar_tarea4).pack(fill="x", padx=10, pady=5)
tk.Button(menu,text="🏆 Créditos",command=mostrar_creditos).pack(fill="x", padx=10, pady=5)

# ==========================================
# PANEL CENTRAL
# ==========================================

contenido = tk.Frame(root, bg=COLOR_FONDO)
contenido.pack(side="top", fill="both", expand=True)

# ==========================================
# TERMINAL
# ==========================================

terminal = scrolledtext.ScrolledText(
    root,
    height=12,
    bg="black",
    fg="#00ff00",
    font=("Consolas", 11)
)

terminal.pack(fill="x")

# ==========================================
# INICIO
# ==========================================

actualizar_hora()
mostrar_inicio()

root.mainloop()
