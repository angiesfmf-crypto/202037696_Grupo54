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
██║      ██
