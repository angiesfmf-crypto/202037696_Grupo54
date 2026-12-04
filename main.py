import tkinter as tk
from tkinter import ttk

# ====================================================
# CONFIGURACIÓN PRINCIPAL
# ====================================================

ventana = tk.Tk()
ventana.title("Proyecto Integrador - Grupo 54")

ventana.state("zoomed")

ventana.configure(bg="#0f172a")

# ====================================================
# COLORES
# ====================================================

FONDO = "#0f172a"
MENU = "#1e293b"
BOTON = "#2563eb"
BOTON_HOVER = "#3b82f6"

TEXTO = "white"
TITULO = "#38bdf8"

# ====================================================
# MARCO PRINCIPAL
# ====================================================

menu_frame = tk.Frame(
    ventana,
    bg=MENU,
    width=250
)

menu_frame.pack(
    side="left",
    fill="y"
)

contenido = tk.Frame(
    ventana,
    bg=FONDO
)

contenido.pack(
    side="right",
    fill="both",
    expand=True
)

# ====================================================
# LIMPIAR
# ====================================================

def limpiar():

    for widget in contenido.winfo_children():
        widget.destroy()

# ====================================================
# INICIO
# ====================================================

def pantalla_inicio():

    limpiar()

    titulo = tk.Label(
        contenido,
        text="PROYECTO INTEGRADOR\nLENGUAJES INTERPRETADOS",
        font=("Segoe UI", 28, "bold"),
        bg=FONDO,
        fg=TITULO
    )

    titulo.pack(pady=40)

    texto = """
GRUPO 54

Integrantes

• Angie Katherine Eraso Eraso
• Julio Andres Armas Pino
• Jhon Mauricio Morales Ruales
"""

    lbl = tk.Label(
        contenido,
        text=texto,
        font=("Segoe UI", 18),
        justify="left",
        bg=FONDO,
        fg=TEXTO
    )

    lbl.pack()

# ====================================================
# TAREA 2
# ====================================================

def tarea2():

    limpiar()

    titulo = tk.Label(
        contenido,
        text="TAREA 2",
        font=("Segoe UI", 30, "bold"),
        bg=FONDO,
        fg="#22c55e"
    )

    titulo.pack(pady=20)

    estudiantes = """

ANGIE KATHERINE ERASO ERASO

Control de Presión
en Red de Gas Natural

[ESPACIO RESERVADO]


--------------------------------------------

JULIO ANDRES ARMAS PINO

Pendiente de integración


--------------------------------------------

JHON MAURICIO MORALES RUALES

Pendiente de integración

"""

    texto = tk.Label(
        contenido,
        text=estudiantes,
        font=("Consolas", 16),
        justify="left",
        bg=FONDO,
        fg="white"
    )

    texto.pack()

# ====================================================
# TAREA 3
# ====================================================

def tarea3():

    limpiar()

    titulo = tk.Label(
        contenido,
        text="TAREA 3",
        font=("Segoe UI", 30, "bold"),
        bg=FONDO,
        fg="#f59e0b"
    )

    titulo.pack(pady=20)

    texto = tk.Label(
        contenido,
        text="""

ANGIE KATHERINE ERASO ERASO

Diccionario Eastron SDM630

[ESPACIO RESERVADO]


JULIO ANDRES ARMAS PINO

Pendiente de integración


JHON MAURICIO MORALES RUALES

Pendiente de integración

""",
        font=("Consolas", 16),
        bg=FONDO,
        fg="white"
    )

    texto.pack()

# ====================================================
# TAREA 4
# ====================================================

def tarea4():

    limpiar()

    titulo = tk.Label(
        contenido,
        text="TAREA 4",
        font=("Segoe UI", 30, "bold"),
        bg=FONDO,
        fg="#ef4444"
    )

    titulo.pack(pady=20)

    texto = tk.Label(
        contenido,
        text="""

ANGIE KATHERINE ERASO ERASO

Optimización de Algoritmos

[ESPACIO RESERVADO]


JULIO ANDRES ARMAS PINO

Pendiente de integración


JHON MAURICIO MORALES RUALES

Pendiente de integración

""",
        font=("Consolas", 16),
        bg=FONDO,
        fg="white"
    )

    texto.pack()

# ====================================================
# CREDITOS
# ====================================================

def creditos():

    limpiar()

    titulo = tk.Label(
        contenido,
        text="CRÉDITOS",
        font=("Segoe UI", 30, "bold"),
        bg=FONDO,
        fg="#a855f7"
    )

    titulo.pack(pady=20)

    texto = tk.Label(
        contenido,
        text="""
PROYECTO INTEGRADOR

Universidad Nacional Abierta y a Distancia

Curso:
Lenguajes Interpretados

Grupo 54

2026
""",
        font=("Segoe UI", 18),
        bg=FONDO,
        fg="white"
    )

    texto.pack()

# ====================================================
# BOTONES
# ====================================================

def crear_boton(texto, comando):

    tk.Button(
        menu_frame,
        text=texto,
        font=("Segoe UI", 12, "bold"),
        bg=BOTON,
        fg="white",
        relief="flat",
        height=2,
        command=comando
    ).pack(
        fill="x",
        padx=10,
        pady=5
    )

# ====================================================
# MENU
# ====================================================

titulo_menu = tk.Label(
    menu_frame,
    text="GRUPO 54",
    font=("Segoe UI", 18, "bold"),
    bg=MENU,
    fg="white"
)

titulo_menu.pack(pady=20)

crear_boton("🏠 Inicio", pantalla_inicio)
crear_boton("📚 Tarea 2", tarea2)
crear_boton("📖 Tarea 3", tarea3)
crear_boton("🚀 Tarea 4", tarea4)
crear_boton("🏆 Créditos", creditos)

# ====================================================
# INICIO
# ====================================================

pantalla_inicio()

ventana.mainloop()
