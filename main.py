import os
import time


def limpiar():
    os.system("cls" if os.name == "nt" else "clear")


def escribir(texto, velocidad=0.03):
    for letra in texto:
        print(letra, end="", flush=True)
        time.sleep(velocidad)
    print()


def pausa():
    input("\nPresione ENTER para continuar...")


def linea():
    print("═" * 70)


def titulo(texto):
    limpiar()
    linea()
    print(texto.center(70))
    linea()


# --------------------------------------------------
# PORTADA
# --------------------------------------------------

def portada():

    titulo("PROYECTO INTEGRADOR - TAREA 5")

    print("""
██╗      ███████╗███╗   ██╗ ██████╗ ██╗   ██╗ █████╗      ███████╗
██║      ██╔════╝████╗  ██║██╔════╝ ██║   ██║██╔══██╗     ██╔════╝
██║      █████╗  ██╔██╗ ██║██║  ███╗██║   ██║███████║     ███████╗
██║      ██╔══╝  ██║╚██╗██║██║   ██║██║   ██║██╔══██║     ╚════██║
███████╗ ███████╗██║ ╚████║╚██████╔╝╚██████╔╝██║  ██║     ███████║
╚══════╝ ╚══════╝╚═╝  ╚═══╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝     ╚══════╝
""")

    escribir("Universidad Nacional Abierta y a Distancia - UNAD")
    escribir("Curso: Lenguajes Interpretados")
    escribir("Grupo 54")

    print("\nIntegrantes:")
    print("• Angie Katherine Eraso Eraso")
    print("• Julio Andres Armas Pino")
    print("• Jhon Mauricio Morales Ruales")

    pausa()


# --------------------------------------------------
# TAREA 2
# --------------------------------------------------

def tarea2():

    titulo("TAREA 2")

    print("""
┌────────────────────────────────────────────┐
│ ESTUDIANTE: ANGIE KATHERINE ERASO ERASO    │
└────────────────────────────────────────────┘
""")

    print("Archivo:")
    print("control_presion_angie.py")
    print("\n[ ESPACIO RESERVADO PARA EL CODIGO ]")

    pausa()

    titulo("TAREA 2")

    print("""
┌────────────────────────────────────────────┐
│ ESTUDIANTE: JULIO ANDRES ARMAS PINO        │
└────────────────────────────────────────────┘
""")

    print("[ PENDIENTE DE INTEGRACION ]")

    pausa()

    titulo("TAREA 2")

    print("""
┌────────────────────────────────────────────┐
│ ESTUDIANTE: JHON MAURICIO MORALES RUALES   │
└────────────────────────────────────────────┘
""")

    print("[ PENDIENTE DE INTEGRACION ]")

    pausa()


# --------------------------------------------------
# TAREA 3
# --------------------------------------------------

def tarea3():

    titulo("TAREA 3")

    print("""
┌────────────────────────────────────────────┐
│ ESTUDIANTE: ANGIE KATHERINE ERASO ERASO    │
└────────────────────────────────────────────┘
""")

    print("Archivo:")
    print("diccionario_medidor_angie.py")
    print("\n[ ESPACIO RESERVADO PARA EL CODIGO ]")

    pausa()

    titulo("TAREA 3")

    print("""
┌────────────────────────────────────────────┐
│ ESTUDIANTE: JULIO ANDRES ARMAS PINO        │
└────────────────────────────────────────────┘
""")

    print("[ PENDIENTE DE INTEGRACION ]")

    pausa()

    titulo("TAREA 3")

    print("""
┌────────────────────────────────────────────┐
│ ESTUDIANTE: JHON MAURICIO MORALES RUALES   │
└────────────────────────────────────────────┘
""")

    print("[ PENDIENTE DE INTEGRACION ]")

    pausa()


# --------------------------------------------------
# TAREA 4
# --------------------------------------------------

def tarea4():

    titulo("TAREA 4")

    print("""
┌────────────────────────────────────────────┐
│ ESTUDIANTE: ANGIE KATHERINE ERASO ERASO    │
└────────────────────────────────────────────┘
""")

    print("Archivo:")
    print("filtrado_termico_optimizado_angie.py")
    print("\n[ ESPACIO RESERVADO PARA EL CODIGO ]")

    pausa()

    titulo("TAREA 4")

    print("""
┌────────────────────────────────────────────┐
│ ESTUDIANTE: JULIO ANDRES ARMAS PINO        │
└────────────────────────────────────────────┘
""")

    print("[ PENDIENTE DE INTEGRACION ]")

    pausa()

    titulo("TAREA 4")

    print("""
┌────────────────────────────────────────────┐
│ ESTUDIANTE: JHON MAURICIO MORALES RUALES   │
└────────────────────────────────────────────┘
""")

    print("[ PENDIENTE DE INTEGRACION ]")

    pausa()


# --------------------------------------------------
# CREDITOS
# --------------------------------------------------

def creditos():

    titulo("CREDITOS")

    print("""
Integrantes:

• Angie Katherine Eraso Eraso
• Julio Andres Armas Pino
• Jhon Mauricio Morales Ruales

Curso:
Lenguajes Interpretados

Universidad:
UNAD
""")

    pausa()


# --------------------------------------------------
# MENU
# --------------------------------------------------

def menu():

    while True:

        titulo("MENU PRINCIPAL")

        print("1. Ver Tarea 2")
        print("2. Ver Tarea 3")
        print("3. Ver Tarea 4")
        print("4. Ver Proyecto Completo")
        print("5. Creditos")
        print("6. Salir")

        opcion = input("\nSeleccione una opcion: ")

        if opcion == "1":
            tarea2()

        elif opcion == "2":
            tarea3()

        elif opcion == "3":
            tarea4()

        elif opcion == "4":
            tarea2()
            tarea3()
            tarea4()

        elif opcion == "5":
            creditos()

        elif opcion == "6":

            titulo("FIN DEL PROYECTO")

            print("""
Gracias por revisar nuestro proyecto.

Grupo 54
Lenguajes Interpretados
UNAD
""")

            break

        else:

            print("\nOpcion invalida")
            time.sleep(1)


portada()
menu()
