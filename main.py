"""Proyecto Integrador - Lenguajes Interpretados - Grupo 54.

Aplicación de escritorio hecha solo con Tkinter estándar.
"""
import contextlib
import queue
import threading
import tkinter as tk
from tkinter import ttk

# =============================================================================
# DATOS: DATOS[tarea][estudiante] = código fuente (texto).
# Para agregar el código de un compañero solo se pega entre ''' ''' en su
# lugar. Si usa input() y print(), se ejecuta tal cual con el botón
# "Ejecutar". Convención del grupo para los mensajes: español con tildes,
# errores con el prefijo "❌ Error:" y líneas de máximo 79 caracteres.
# =============================================================================
ESTUDIANTES = ["Angie", "Julio", "Jhon", "Cristian"]
INTEGRANTES = [
    "Angie Katherine Eraso Eraso",
    "Julio Andres Armas Pino",
    "Jhon Mauricio Morales Ruales",
    "Cristian Alejandro Tovar Garcia",
]

PENDIENTE = '''# Pendiente de integración
print("El código de este estudiante aún no ha sido agregado.")'''

DATOS = {
    "Tarea 2": {
        "Angie": r'''# TAREA 2 - LENGUAJES INTERPRETADOS
# Escenario 2: Dosificación de Presión en Red de Gas Natural
# Autor: Angie Katherine Eraso Eraso

import math

# Validación de la entrada: solo se acepta un número no negativo
while True:
    try:
        presion = float(input(
            "Ingrese la presión actual en Bar (escriba un número, ej: 3.5): "
        ))
    except ValueError:
        print("❌ Error: debe ingresar un NÚMERO (ejemplo: 3.5), "
              "no letras ni símbolos.")
        print("   La presión se usa en comparaciones y operaciones "
              "matemáticas, y el texto no se puede calcular.")
        continue
    if not math.isfinite(presion) or presion < 0:
        print("❌ Error: la presión debe ser un número real mayor o "
              "igual a 0 Bar.")
        print("   Una presión negativa (o valores como nan e inf) no es "
              "una lectura válida del sensor de la red de gas.")
        continue
    break

for lectura in range(10):  # Realiza un máximo de 10 lecturas de presión

    if presion >= 6.0:
        print("CRÍTICO: Ruptura inminente. Abortar.")
        break  # Fin inmediato por condición crítica de seguridad

    elif presion < 2.0:
        print("Acción: Inyectando presión a la red")
        presion += 0.5  # Incrementa la presión cuando es insuficiente

    elif 2.0 <= presion <= 4.5:
        print("Acción: Flujo nominal estabilizado")
        presion += 0.1  # Mantiene la operación normal con ajuste gradual

    else:
        print("Acción: Purga de emergencia abierta")
        presion -= 0.8  # Reduce la presión cuando supera el rango nominal

    print("Lectura:", lectura + 1)
    print("Presión:", round(presion, 2), "Bar")''',
        "Julio": r'''# TAREA 2 - LENGUAJES INTERPRETADOS
# Escenario 4: Control de caudal en una destiladora
# Autor: Julio Andres Armas Pino

import math

# Validación de la entrada: solo se acepta un número no negativo
while True:
    try:
        caudal = float(input(
            "Ingrese el caudal inicial en L/min "
            "(escriba un número, ej: 15.0): "
        ))
    except ValueError:
        print("❌ Error: debe ingresar un NÚMERO (ejemplo: 15.0), "
              "no letras ni símbolos.")
        print("   El caudal se compara y se modifica con operaciones "
              "matemáticas, y el texto no se puede calcular.")
        continue
    if not math.isfinite(caudal) or caudal < 0:
        print("❌ Error: el caudal debe ser un número real mayor o "
              "igual a 0 L/min.")
        print("   Un caudal negativo (o valores como nan e inf) no tiene "
              "sentido físico: el flujo de la destiladora se mide en "
              "positivo.")
        continue
    break

for ciclo in range(50):
    print(f"\nCiclo {ciclo + 1}")
    print(f"Caudal actual: {caudal:.1f} L/min")

    if caudal > 25:
        print("VALIDACIÓN: Lote descartado por turbulencia")
        break

    elif caudal < 12:
        print("Ajuste: Abriendo electroválvula de entrada")
        caudal += 1.5

    elif 12 <= caudal <= 18:
        print("Ajuste: Caudal de destilación en zona óptima")
        caudal += 0.1

    else:
        print("Ajuste: Cerrando compuerta por exceso de flujo")
        caudal -= 2.0

print("\nControl de caudal finalizado.")''',
        "Jhon": r'''# TAREA 2 - LENGUAJES INTERPRETADOS
# Escenario 1: Control de temperatura en autoclave de alimentos (MAX31855)
# Autor: Jhon Mauricio Morales Ruales

import math

MAX_LECTURAS = 100  # Límite de seguridad: el lazo siempre termina

# Validación de la entrada: solo se acepta un número real
while True:
    try:
        temperatura = float(input(
            "Ingrese la temperatura inicial del autoclave en °C "
            "(escriba un número, ej: 110): "
        ))
    except ValueError:
        print("❌ Error: debe ingresar un NÚMERO (ejemplo: 110), "
              "no letras ni símbolos.")
        print("   La temperatura se compara con los umbrales de "
              "esterilización, y el texto no se puede calcular.")
        continue
    if not math.isfinite(temperatura):
        print("❌ Error: la temperatura debe ser un número real.")
        print("   Valores como nan o inf no son una lectura válida "
              "del termopar MAX31855.")
        continue
    break

sistema_activo = True
lecturas = 0
print(f"Supervisión iniciada (T_inicial: {temperatura:.1f} °C)")

while sistema_activo and lecturas < MAX_LECTURAS:
    lecturas += 1

    # 1. Parada de emergencia por temperatura crítica (> 130 °C)
    if temperatura > 130:
        print(f"[{temperatura:.1f} °C] ALERTA CRÍTICA: "
              "Parada de emergencia.")
        sistema_activo = False  # Interrumpe el lazo

    # 2. Calentamiento (< 115 °C)
    elif temperatura < 115:
        print(f"[{temperatura:.1f} °C] Estado: Calentando autoclave.")
        temperatura += 2

    # 3. Fase estable de esterilización (115 °C - 121 °C)
    elif 115 <= temperatura <= 121:
        print(f"[{temperatura:.1f} °C] Estado: Fase estable de "
              "esterilización.")
        temperatura += 1

    # 4. Sobretemperatura (> 121 °C y <= 130 °C)
    else:
        print(f"[{temperatura:.1f} °C] ADVERTENCIA: Sobretemperatura, "
              "riesgo para el producto.")
        temperatura += 3  # Simula que sigue subiendo hacia la parada

if sistema_activo:
    print(f"\nSe alcanzó el límite de seguridad de {MAX_LECTURAS} "
          "lecturas.")

print("\n=== CONTROL DEL AUTOCLAVE FINALIZADO ===")''',
        "Cristian": r'''# TAREA 2 - LENGUAJES INTERPRETADOS
# Escenario 5: Gestión de voltaje en banco de baterías de nodo UNAD (INA219)
# Autor: Cristian Alejandro Tovar Garcia

import math

# Validación de la entrada: solo se acepta un número no negativo
while True:
    try:
        voltios = float(input(
            "Ingrese el voltaje inicial del banco en V "
            "(escriba un número, ej: 19.0): "
        ))
    except ValueError:
        print("❌ Error: debe ingresar un NÚMERO (ejemplo: 19.0), "
              "no letras ni símbolos.")
        print("   El voltaje se compara con los umbrales de protección, "
              "y el texto no se puede calcular.")
        continue
    if not math.isfinite(voltios) or voltios < 0:
        print("❌ Error: el voltaje debe ser un número real mayor o "
              "igual a 0 V.")
        print("   Un banco de baterías no entrega un voltaje negativo "
              "(ni valores como nan o inf) en la lectura del INA219.")
        continue
    break

chequeo_baterias = True
print(f"Supervisión iniciada (V_inicial: {voltios:.1f} V)")

try:
    while chequeo_baterias:
        # 1. Parada crítica por sobretensión (> 30.0 V)
        if voltios > 30.0:
            print(f"[{voltios:.1f} V] PELIGRO: Sobretensión extrema. "
                  "Fusible abierto.")
            chequeo_baterias = False  # Interrumpe el lazo

        # 2. Corte por descarga profunda (< 21.0 V)
        elif voltios < 21.0:
            print(f"[{voltios:.1f} V] Protección: Desconexión de carga "
                  "por descarga.")
            voltios += 1.0  # Recuperación progresiva de carga

        # 3. Flotación nominal (21.0 V - 27.5 V)
        elif 21.0 <= voltios <= 27.5:
            print(f"[{voltios:.1f} V] Protección: Sistema operativo "
                  "en flotación.")
            voltios += 2.0  # Avance simulado a la siguiente zona

        # 4. Disipación térmica (> 27.5 V y <= 30.0 V)
        else:
            print(f"[{voltios:.1f} V] Protección: Disipador térmico "
                  "activado.")
            voltios += 1.5  # Avance hacia la parada crítica

except TypeError as err:
    print(f"❌ Error de tipo de dato en el INA219: {err}")

print("\n=== MONITOREO FINALIZADO / LAZO INTERRUMPIDO ===")''',
    },
    "Tarea 3": {
        "Angie": r'''# TAREA 3 - LENGUAJES INTERPRETADOS
# Escenario 4: Medidor Eastron SDM630
# Autor: Angie Katherine Eraso Eraso

medidor = {
    "0x00": {
        "name": "Voltage L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250
    },

    "0x06": {
        "name": "Current L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100
    },

    "0x46": {
        "name": "Frequency",
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52
    }
}

print("=" * 40)
print("REGISTROS DISPONIBLES")
print("=" * 40)
print("0x00 -> Voltage L1")
print("0x06 -> Current L1")
print("0x46 -> Frequency")

# Máximo de consultas permitidas
max_consultas = 3
consulta = 0

while consulta < max_consultas:

    registro = input(
        "\nIngrese el registro a consultar (escriba 0x00, 0x06 o 0x46): "
    ).strip().lower()

    if registro not in medidor:
        print("❌ Error: registro no válido. Debe escribir exactamente "
              "0x00, 0x06 o 0x46.")
        print("   Solo esas direcciones existen en el mapa de memoria "
              "del medidor Eastron SDM630.")
        print(f"   Consultas restantes: {max_consultas - consulta - 1}")
        consulta += 1
        continue

    print("\n¿Qué dato desea consultar?")
    print("1. Nombre del registro")
    print("2. Fase")
    print("3. Formato de dato")
    print("4. Umbral de alarma")

    opcion = input(
        "\nSeleccione una opción (escriba un número entero del 1 al 4): "
    )

    if opcion == "1":
        campo = "name"

    elif opcion == "2":
        campo = "phase"

    elif opcion == "3":
        campo = "data_format"

    elif opcion == "4":
        campo = "alarm_threshold"

    else:
        print("❌ Error: opción no válida. Debe escribir un número "
              "entero del 1 al 4.")
        print("   Cada número corresponde a un dato del registro; "
              "cualquier otra entrada no se puede interpretar.")
        print(f"   Consultas restantes: {max_consultas - consulta - 1}")
        consulta += 1
        continue

    print("\n" + "=" * 40)
    print("RESULTADO DE LA CONSULTA")
    print("=" * 40)
    print(f"Registro seleccionado: {registro}")
    print(f"{campo} = {medidor[registro][campo]}")

    consulta += 1

print("\nLímite de consultas alcanzado.")''',
        "Julio": r'''# TAREA 3 - LENGUAJES INTERPRETADOS
# Escenario 5: Controlador de carga solar fotovoltaica
# Autor: Julio Andres Armas Pino

controlador_solar = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False
    }
}


def consultar_registro(consulta):
    """Busca un registro por dirección hexadecimal o por nombre."""
    consulta = consulta.strip()

    # Buscar por dirección hexadecimal
    registro = controlador_solar.get(consulta.lower())

    # Si no existe la dirección, buscar por nombre
    if registro is None:
        for datos in controlador_solar.values():
            if datos.get("hardware_source") == consulta.upper():
                registro = datos
                break

    # Mostrar el resultado
    if registro is not None:
        print("\nRegistro encontrado:")
        print("Origen del hardware:", registro.get("hardware_source"))
        print("Límite numérico:", registro.get("max_safe_value"))
        print("Bandera del sistema:", registro.get("system_flag"))

    else:
        print("\n❌ Error: no se encontró el registro.")
        print("   Verifique la dirección o el nombre ingresado.")


print("CONSULTA DE REGISTROS DEL CONTROLADOR SOLAR")
print("Direcciones: 0x10, 0x11, 0x15")
print("Nombres: PV_ARRAY, BATTERY, LOAD_RELAY")

nombres_validos = [
    datos["hardware_source"] for datos in controlador_solar.values()
]

# Validación de la entrada: solo se acepta una dirección o un nombre que
# exista en el controlador
while True:
    consulta = input(
        "\nIngrese una dirección (0x10, 0x11, 0x15) o un nombre "
        "(PV_ARRAY, BATTERY, LOAD_RELAY): "
    ).strip()
    if (consulta.lower() in controlador_solar
            or consulta.upper() in nombres_validos):
        break
    print("❌ Error: entrada no válida. Escriba una dirección "
          "(0x10, 0x11, 0x15) o un nombre (PV_ARRAY, BATTERY, LOAD_RELAY).")
    print("   Solo esos registros existen en el controlador de carga "
          "solar; cualquier otro texto no corresponde a un hardware.")

consultar_registro(consulta)''',
        "Jhon": r'''# TAREA 3 - LENGUAJES INTERPRETADOS
# Mapa de registros del sensor ambiental BME680
# Autor: Jhon Mauricio Morales Ruales

mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

MAX_INTENTOS = 5
intentos = 0

print("=== SISTEMA DE CONSULTA SEGURA BME680 ===")
print("Direcciones: 0x60, 0x61, 0x62")
print("Campos: status, calib_val, limit")

while intentos < MAX_INTENTOS:
    consulta = input(
        "\nIngrese una dirección (0x60, 0x61, 0x62), un campo "
        "(status, calib_val, limit) o SALIR: "
    ).strip().lower()

    if consulta == "salir":
        print("Sesión finalizada por el usuario.")
        break

    intentos += 1

    # Buscar una dirección hexadecimal
    datos = mapa_bme680.get(consulta)

    if datos is not None:
        print(f"\nDirección: {consulta}")
        print("Especificaciones:")
        for campo, valor in datos.items():
            print(f"  {campo}: {valor}")

    else:
        # Buscar un nombre de campo en todas las direcciones
        encontrado = False
        for direccion, registro in mapa_bme680.items():
            if consulta in registro:
                print(f"{direccion} -> {consulta}: {registro[consulta]}")
                encontrado = True

        if not encontrado:
            print(f"❌ Error: '{consulta}' no es una dirección ni un "
                  "campo válido.")
            print("   Escriba 0x60, 0x61 o 0x62, o uno de los campos "
                  "status, calib_val o limit.")

    print(f"Consulta {intentos}/{MAX_INTENTOS}")

if intentos == MAX_INTENTOS:
    print("\nSe alcanzó el máximo de consultas.")

print("\n=== PROGRAMA FINALIZADO ===")''',
        "Cristian": r'''# TAREA 3 - LENGUAJES INTERPRETADOS
# Escenario 2: Mapa de memoria del sensor MPU6050 (datasheet del fabricante)
# Autor: Cristian Alejandro Tovar Garcia

REGISTRO_MPU = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xE0,
        "sampling_rate": 1000
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100
    }
}

max_consultas = 3
print(f"Mapa de memoria MPU6050 (límite: {max_consultas} consultas)")

for numero in range(1, max_consultas + 1):
    direccion = input(
        f"\nConsulta {numero}/{max_consultas} - Escriba la dirección "
        "(0x3B, 0x3D o 0x6B) o la palabra SALIR: "
    )

    # Escribir SALIR termina la sesión
    if direccion.strip().upper() == "SALIR":
        print("\nSesión finalizada por el usuario.")
        break

    # Normaliza el formato: 0x3b -> 0x3B
    direccion = direccion.strip()
    if direccion.lower().startswith("0x"):
        direccion = "0x" + direccion[2:].upper()

    print(f"--- Consulta [{numero}/{max_consultas}] ---")

    datos_registro = REGISTRO_MPU.get(direccion)

    if datos_registro:
        mascara = datos_registro.get("bit_mask")
        tasa = datos_registro.get("sampling_rate")
        print(f"REGISTRO ENCONTRADO EN {direccion}:")
        print(f"  Nombre de registro: {datos_registro.get('register_name')}")
        print(f"  Máscara de bits   : {hex(mascara)} ({mascara})")
        print(f"  Tasa de muestreo  : {tasa} Hz")
    else:
        print(f"❌ Error: la dirección '{direccion}' no es válida. Debe "
              "escribir 0x3B, 0x3D o 0x6B (o SALIR).")
        print("   Solo esas direcciones existen en el mapa de memoria "
              "del MPU6050.")
        print(f"   Consultas restantes: {max_consultas - numero}")

print("\n=== PROGRAMA FINALIZADO EXITOSAMENTE ===")''',
    },
    "Tarea 4": {
        "Angie": r'''# TAREA 4 - LENGUAJES INTERPRETADOS
# Escenario 2: Filtrado de ruido térmico en caldera
# Autor: Angie Katherine Eraso Eraso
import time


def filtrar_ruido_termico_original(temperaturas):
    """Algoritmo original: recalcula la suma en cada lectura, O(N²)."""
    filtradas = []
    for i in range(len(temperaturas)):
        promedio = sum(temperaturas[:i + 1]) / (i + 1)
        filtradas.append(promedio)
    return filtradas


def filtrar_ruido_termico(temperaturas):
    """
    Calcula el promedio acumulado de una secuencia de temperaturas.
    Algoritmo optimizado: mantiene la suma acumulada, O(N).

    Parámetros:
        temperaturas (list): Lista de mediciones de temperatura.

    Retorna:
        list: Lista de promedios acumulados.
    """

    temperaturas_filtradas = []
    suma_acumulada = 0

    for i, temperatura in enumerate(temperaturas):
        suma_acumulada += temperatura
        promedio = suma_acumulada / (i + 1)
        temperaturas_filtradas.append(promedio)

    return temperaturas_filtradas


temperaturas_caldera = [110.5, 112.3, 115.8, 111.2, 118.4] * 2000
repeticiones = 3

print("=" * 50)
print("FILTRADO DE RUIDO TÉRMICO - CALDERA")
print("=" * 50)
print("Midiendo tiempos de CPU, espere un momento...")

# Versión original: recalcula la suma completa en cada lectura
tiempos_original_ms = []
for _ in range(repeticiones):
    inicio = time.perf_counter()
    resultado_original = filtrar_ruido_termico_original(temperaturas_caldera)
    tiempos_original_ms.append((time.perf_counter() - inicio) * 1000)

# Versión optimizada: suma acumulada
tiempos_optimizado_ms = []
for _ in range(repeticiones):
    inicio = time.perf_counter()
    resultado = filtrar_ruido_termico(temperaturas_caldera)
    tiempos_optimizado_ms.append((time.perf_counter() - inicio) * 1000)

# Se toma el mínimo de las repeticiones para reducir el ruido del sistema
t_original = min(tiempos_original_ms)
t_optimizado = min(tiempos_optimizado_ms)
reduccion = (1 - t_optimizado / t_original) * 100
aceleracion = t_original / t_optimizado
mismo_resultado = all(
    abs(a - b) < 1e-9 for a, b in zip(resultado_original, resultado)
)
texto_igual = "SÍ" if mismo_resultado else "NO"

print("\nPrimeros valores filtrados (versión optimizada):")
print([round(x, 2) for x in resultado[:10]])

print("\n" + "-" * 50)
print(f"Lecturas procesadas        : {len(temperaturas_caldera)}")
print("Complejidad original       : O(N²)")
print("Complejidad optimizada     : O(N)")
print(f"Tiempo original            : {t_original:.3f} ms")
print(f"Tiempo optimizado          : {t_optimizado:.3f} ms")
print(f"Reducción del tiempo de CPU: {reduccion:.2f} %")
print(f"Aceleración                : {aceleracion:.1f} veces más rápido")
print(f"Mismo resultado en ambas versiones: {texto_igual}")
print("-" * 50)''',
        "Julio": r'''# TAREA 4 - LENGUAJES INTERPRETADOS
# Escenario 5: Control de posicionamiento de servomotores
# Autor: Julio Andres Armas Pino
import time

angulos_eje_robot = [45.5, 90.2, 12.3, 179.9] * 4000


def procesar_coordenadas_servo_original(angulos):
    """Algoritmo original: convierte cada ángulo a texto y lo corta."""
    angulos_enteros = []
    for angulo in angulos:
        angulos_enteros.append(int(str(angulo).split('.')[0]))
    return angulos_enteros


def procesar_coordenadas_servo(angulos):
    """Algoritmo optimizado: convierte cada ángulo con int() directo."""
    angulos_enteros = []
    for angulo in angulos:
        valor_final = int(angulo)
        angulos_enteros.append(valor_final)
    return angulos_enteros


repeticiones = 5

print("=" * 50)
print("POSICIONAMIENTO DE SERVOMOTORES - ROBOT")
print("=" * 50)
print("Midiendo tiempos de CPU, espere un momento...")

# Versión original: conversión a texto y corte con split()
tiempos_original_ms = []
for _ in range(repeticiones):
    inicio = time.perf_counter()
    resultado_original = procesar_coordenadas_servo_original(
        angulos_eje_robot
    )
    tiempos_original_ms.append((time.perf_counter() - inicio) * 1000)

# Versión optimizada: int() directo sobre el número
tiempos_optimizado_ms = []
for _ in range(repeticiones):
    inicio = time.perf_counter()
    resultado = procesar_coordenadas_servo(angulos_eje_robot)
    tiempos_optimizado_ms.append((time.perf_counter() - inicio) * 1000)

# Se toma el mínimo de las repeticiones para reducir el ruido del sistema
t_original = min(tiempos_original_ms)
t_optimizado = min(tiempos_optimizado_ms)
reduccion = (1 - t_optimizado / t_original) * 100
aceleracion = t_original / t_optimizado
texto_igual = "SÍ" if resultado_original == resultado else "NO"

print("\nPrimeros 8 resultados:", resultado[:8])
print("Últimos 4 resultados:", resultado[-4:])

print("\n" + "-" * 50)
print(f"Ángulos procesados         : {len(resultado)}")
print(f"Tiempo original            : {t_original:.3f} ms")
print(f"Tiempo optimizado          : {t_optimizado:.3f} ms")
print(f"Reducción del tiempo de CPU: {reduccion:.2f} %")
print(f"Aceleración                : {aceleracion:.1f} veces más rápido")
print(f"Mismo resultado en ambas versiones: {texto_igual}")
print("-" * 50)''',
        "Jhon": r'''# TAREA 4 - LENGUAJES INTERPRETADOS
# Escenario 1: Procesamiento de alertas por sobrecorriente en subestación
# Autor: Jhon Mauricio Morales Ruales
import random
import time

LIMITE_CORRIENTE_A = 25.0

# Historial de lecturas de corriente de la subestación (30 000 datos)
historial_corriente = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000


def verificar_sobrecorriente_original(valor, historial):
    """Algoritmo original: busca la lectura en la lista completa, O(N)."""
    existe = valor in historial
    return existe, existe and valor > LIMITE_CORRIENTE_A


def verificar_sobrecorriente(valor, lecturas_registradas):
    """Algoritmo optimizado: busca la lectura en un conjunto, O(1)."""
    existe = valor in lecturas_registradas
    return existe, existe and valor > LIMITE_CORRIENTE_A


repeticiones = 5

print("=" * 50)
print("ALERTAS DE SOBRECORRIENTE - SUBESTACIÓN")
print("=" * 50)
print("Midiendo tiempos de CPU, espere un momento...")

# Consultas de prueba: valores del historial y valores que no existen
generador = random.Random(42)
consultas = [
    generador.choice([30.2, 12.8, 4.5, 1.5, 99.9, 0.7])
    for _ in range(2000)
]

# Costo único de convertir el historial en un conjunto (set)
inicio = time.perf_counter()
lecturas_registradas = set(historial_corriente)
t_conjunto = (time.perf_counter() - inicio) * 1000

# Versión original: búsqueda lineal en la lista
tiempos_original_ms = []
for _ in range(repeticiones):
    inicio = time.perf_counter()
    resultado_original = [
        verificar_sobrecorriente_original(valor, historial_corriente)
        for valor in consultas
    ]
    tiempos_original_ms.append((time.perf_counter() - inicio) * 1000)

# Versión optimizada: búsqueda en el conjunto
tiempos_optimizado_ms = []
for _ in range(repeticiones):
    inicio = time.perf_counter()
    resultado = [
        verificar_sobrecorriente(valor, lecturas_registradas)
        for valor in consultas
    ]
    tiempos_optimizado_ms.append((time.perf_counter() - inicio) * 1000)

# Se toma el mínimo de las repeticiones para reducir el ruido del sistema
t_original = min(tiempos_original_ms)
t_optimizado = min(tiempos_optimizado_ms)
reduccion = (1 - t_optimizado / t_original) * 100
aceleracion = t_original / t_optimizado
alertas = sum(1 for _, alerta in resultado if alerta)
texto_igual = "SÍ" if resultado_original == resultado else "NO"

print("\nPrimeras 5 consultas (versión optimizada):")
for valor, (existe, alerta) in zip(consultas[:5], resultado[:5]):
    estado = "ALERTA DE SOBRECORRIENTE" if alerta else "Normal"
    print(f"  {valor:5.1f} A | En el historial: {existe} | {estado}")

print("\n" + "-" * 50)
print(f"Consultas procesadas       : {len(consultas)}")
print(f"Alertas de sobrecorriente  : {alertas}")
print("Complejidad original       : O(N) por consulta")
print("Complejidad optimizada     : O(1) por consulta")
print(f"Costo único de crear el set: {t_conjunto:.3f} ms")
print(f"Tiempo original            : {t_original:.3f} ms")
print(f"Tiempo optimizado          : {t_optimizado:.3f} ms")
print(f"Reducción del tiempo de CPU: {reduccion:.2f} %")
print(f"Aceleración                : {aceleracion:.1f} veces más rápido")
print(f"Mismo resultado en ambas versiones: {texto_igual}")
print("-" * 50)''',
        "Cristian": r'''# TAREA 4 - LENGUAJES INTERPRETADOS
# Escenario 3: Optimización del monitoreo de presión hidráulica
# Autor: Cristian Alejandro Tovar Garcia
import random
import time

UMBRAL_PRESION_ALTA_BAR = 5.0
MENSAJE_PRESION_ALTA = "Presión alta"
MENSAJE_PRESION_ESTABLE = "Presión estable"
HISTORICO_BASE_BAR = [1.2, 3.4, 5.6, 2.1, 4.5] * 3000

# Tiempos del código original medidos en Google Colab (Tarea 4, Paso 2)
TIEMPO_COLAB_ORIGINAL_MS = 56.119
TIEMPO_COLAB_OPTIMIZADO_MS = 0.495


def evaluar_estado_presion(lectura_actual_bar):
    """Devuelve el mensaje de estado según el umbral de 5.0 bar."""
    if lectura_actual_bar > UMBRAL_PRESION_ALTA_BAR:
        return MENSAJE_PRESION_ALTA
    return MENSAJE_PRESION_ESTABLE


def verificar_presion_original(lectura_actual_bar, historico_bar):
    """Algoritmo original: copia todo el histórico en cada lectura, O(N)."""
    copia_memoria = historico_bar.copy()
    copia_memoria.append(lectura_actual_bar)
    return copia_memoria, evaluar_estado_presion(lectura_actual_bar)


def verificar_cambios_histeresis(lectura_actual_bar, historico_bar):
    """Algoritmo optimizado: agrega la lectura en el mismo lugar, O(1)."""
    historico_bar.append(lectura_actual_bar)
    return evaluar_estado_presion(lectura_actual_bar)


repeticiones = 5

print("=" * 50)
print("MONITOREO DE PRESIÓN HIDRÁULICA")
print("=" * 50)
print("Midiendo tiempos de CPU, espere un momento...")

generador = random.Random(42)
lecturas = [round(generador.uniform(0.5, 7.0), 2) for _ in range(1000)]

# Versión original: copia completa del histórico por cada lectura
tiempos_original_ms = []
for _ in range(repeticiones):
    historico_original = list(HISTORICO_BASE_BAR)
    estados_original = []
    inicio = time.perf_counter()
    for lectura in lecturas:
        historico_original, estado = verificar_presion_original(
            lectura, historico_original
        )
        estados_original.append(estado)
    tiempos_original_ms.append((time.perf_counter() - inicio) * 1000)

# Versión optimizada: append() sobre la misma lista
tiempos_optimizado_ms = []
for _ in range(repeticiones):
    historico_optimizado = list(HISTORICO_BASE_BAR)
    estados_optimizado = []
    inicio = time.perf_counter()
    for lectura in lecturas:
        estados_optimizado.append(
            verificar_cambios_histeresis(lectura, historico_optimizado)
        )
    tiempos_optimizado_ms.append((time.perf_counter() - inicio) * 1000)

# Se toma el mínimo de las repeticiones para reducir el ruido del sistema
t_original = min(tiempos_original_ms)
t_optimizado = min(tiempos_optimizado_ms)
reduccion = (1 - t_optimizado / t_original) * 100
aceleracion = t_original / t_optimizado
alertas = estados_optimizado.count(MENSAJE_PRESION_ALTA)
mismo_resultado = (estados_original == estados_optimizado
                   and historico_original == historico_optimizado)
texto_igual = "SÍ" if mismo_resultado else "NO"

print("\nPrimeras 5 lecturas (versión optimizada):")
for lectura, estado in zip(lecturas[:5], estados_optimizado[:5]):
    print(f"  {lectura:5.2f} bar -> {estado}")

print("\n" + "-" * 50)
print(f"Lecturas procesadas        : {len(lecturas)}")
print(f"Alertas de presión alta    : {alertas}")
print(f"Tamaño final del histórico : {len(historico_optimizado)} datos")
print("Complejidad original       : O(N) por lectura")
print("Complejidad optimizada     : O(1) por lectura")
print(f"Tiempo original            : {t_original:.3f} ms")
print(f"Tiempo optimizado          : {t_optimizado:.3f} ms")
print(f"Reducción del tiempo de CPU: {reduccion:.2f} %")
print(f"Aceleración                : {aceleracion:.1f} veces más rápido")
print(f"Mismo resultado en ambas versiones: {texto_igual}")
print("-" * 50)
print(f"Referencia Colab: {TIEMPO_COLAB_ORIGINAL_MS} ms -> "
      f"{TIEMPO_COLAB_OPTIMIZADO_MS} ms (99.12 %)")''',
    },
}

# =============================================================================
# APARIENCIA
# =============================================================================
FONDO, MENU, PANEL = "#0f172a", "#1e293b", "#1e1e1e"
AZUL, VERDE, AMARILLO = "#38bdf8", "#22c55e", "#f59e0b"
ROJO, BLANCO, GRIS = "#ef4444", "#ffffff", "#94a3b8"
RESALTE = "#334155"
MONO = ("Consolas", 12)
INTERVALO_SALIDA_MS = 30


def poner(widget, texto):
    """Reemplaza todo el texto de un Text de solo lectura."""
    widget.config(state="normal")
    widget.delete("1.0", "end")
    widget.insert("1.0", texto)
    widget.config(state="disabled")


class Salida:
    """Reemplaza stdout para que print() escriba en la terminal de la app.

    El hilo del programa no toca Tkinter: solo deja el texto en una cola,
    y el hilo principal lo lee y lo muestra.
    """

    def __init__(self, cola_salida, id_ejecucion):
        self.cola_salida = cola_salida
        self.id_ejecucion = id_ejecucion

    def write(self, texto):
        self.cola_salida.put((self.id_ejecucion, "texto", texto))

    def flush(self):
        pass


class App(tk.Tk):
    """Ventana principal del proyecto integrador."""

    def __init__(self):
        super().__init__()
        self.title("Proyecto Integrador - Grupo 54")
        self.configure(bg=FONDO)
        try:
            self.state("zoomed")
        except tk.TclError:
            self.attributes("-zoomed", True)

        self.cola_entrada = queue.Queue()   # Datos que escribe el usuario
        self.cola_salida = queue.Queue()    # Mensajes del hilo del programa
        self.corriendo = False
        self.detenido = False
        self.uso_input = False
        self.tarea = None
        self.codigo_actual = ""
        self.id_ejecucion = 0     # Número de la última ejecución lanzada
        self.id_visible = 0       # Ejecución cuya salida se muestra
        self.bucle = tk.BooleanVar(value=True)

        self._estilo()
        self._menu()
        self.contenido = tk.Frame(self, bg=FONDO)
        self.contenido.pack(side="left", fill="both", expand=True)
        self.contenido.grid_rowconfigure(0, weight=1)
        self.contenido.grid_columnconfigure(0, weight=1)
        self._inicio()
        self._vista_tarea()
        self.mostrar("Inicio")
        self.after(INTERVALO_SALIDA_MS, self._procesar_salida)

    # ------------------------------------------------------------ construcción
    def _estilo(self):
        estilo = ttk.Style(self)
        estilo.theme_use("clam")
        estilo.configure(
            "TCombobox", fieldbackground=MENU, background=MENU,
            foreground=BLANCO, arrowcolor=BLANCO, padding=5
        )
        estilo.map(
            "TCombobox",
            fieldbackground=[("readonly", MENU)],
            foreground=[("readonly", BLANCO)]
        )
        self.option_add("*TCombobox*Listbox.background", MENU)
        self.option_add("*TCombobox*Listbox.foreground", BLANCO)

    def _menu(self):
        barra = tk.Frame(self, bg=MENU, width=230)
        barra.pack(side="left", fill="y")
        barra.pack_propagate(False)
        tk.Label(
            barra, text="GRUPO 54", font=("Segoe UI", 18, "bold"),
            bg=MENU, fg=BLANCO
        ).pack(pady=25)
        self.botones = {}
        for nombre in ["Inicio", *DATOS]:
            boton = tk.Button(
                barra, text=nombre, anchor="w", relief="flat", bd=0,
                padx=20, pady=12, font=("Segoe UI", 12), bg=MENU,
                fg=BLANCO, activebackground=RESALTE,
                activeforeground=BLANCO, cursor="hand2",
                command=lambda n=nombre: self.mostrar(n)
            )
            boton.pack(fill="x")
            self.botones[nombre] = boton

    def _inicio(self):
        self.inicio = tk.Frame(self.contenido, bg=FONDO)
        self.inicio.grid(row=0, column=0, sticky="nsew")
        centro = tk.Frame(self.inicio, bg=FONDO)
        centro.place(relx=0.5, rely=0.5, anchor="center")
        titulos = [
            ("PROYECTO INTEGRADOR", ("Segoe UI", 36, "bold"), AZUL),
            ("Lenguajes Interpretados", ("Segoe UI", 22), BLANCO),
            ("GRUPO 54", ("Segoe UI", 20, "bold"), AMARILLO),
            ("Integrantes:", ("Segoe UI", 14), GRIS),
        ]
        for texto, fuente, color in titulos:
            tk.Label(
                centro, text=texto, font=fuente, bg=FONDO, fg=color
            ).pack(pady=6)
        for nombre in INTEGRANTES:
            tk.Label(
                centro, text="•  " + nombre, font=("Segoe UI", 15),
                bg=FONDO, fg=BLANCO
            ).pack(pady=2)

    def _vista_tarea(self):
        self.vista = tk.Frame(self.contenido, bg=FONDO)
        self.vista.grid(row=0, column=0, sticky="nsew")
        self._barra_superior()

        panel = tk.PanedWindow(
            self.vista, orient="vertical", bg=FONDO, sashwidth=6, bd=0
        )
        panel.pack(fill="both", expand=True, padx=20, pady=(0, 15))
        self._panel_codigo(panel)
        self._panel_terminal(panel)

    def _barra_superior(self):
        top = tk.Frame(self.vista, bg=FONDO)
        top.pack(fill="x", padx=20, pady=12)
        self.titulo = tk.Label(
            top, font=("Segoe UI", 22, "bold"), bg=FONDO, fg=VERDE
        )
        self.titulo.pack(side="left")
        self.btn_run = tk.Button(
            top, text="▶  Ejecutar", bg=VERDE, fg="black", relief="flat",
            font=("Segoe UI", 11, "bold"), padx=14, command=self.ejecutar
        )
        self.btn_run.pack(side="right", padx=(10, 0))
        tk.Button(
            top, text="■  Detener", bg=ROJO, fg=BLANCO, relief="flat",
            padx=14, font=("Segoe UI", 11, "bold"),
            command=self.detener_desde_boton
        ).pack(side="right", padx=5)
        tk.Checkbutton(
            top, text="Repetir en bucle", variable=self.bucle, bg=FONDO,
            fg=BLANCO, selectcolor=MENU, activebackground=FONDO,
            activeforeground=BLANCO, font=("Segoe UI", 11)
        ).pack(side="right", padx=10)
        self.selector = ttk.Combobox(
            top, values=ESTUDIANTES, state="readonly", width=14,
            font=("Segoe UI", 12)
        )
        self.selector.current(0)
        self.selector.pack(side="right", padx=15)
        self.selector.bind(
            "<<ComboboxSelected>>",
            lambda _evento: self.cargar(self.tarea, self.selector.get())
        )
        tk.Label(
            top, text="Estudiante:", bg=FONDO, fg=GRIS,
            font=("Segoe UI", 12)
        ).pack(side="right")

    def _panel_codigo(self, panel):
        marco = tk.LabelFrame(
            panel, text=" Código fuente ", bg=PANEL, fg=BLANCO,
            font=("Segoe UI", 10, "bold")
        )
        self.codigo = tk.Text(
            marco, bg=PANEL, fg="#d4d4d4", font=MONO, bd=0, padx=10,
            pady=8, wrap="none", state="disabled", height=14
        )
        self.codigo.pack(fill="both", expand=True)
        panel.add(marco, stretch="always", minsize=150)

    def _panel_terminal(self, panel):
        marco = tk.LabelFrame(
            panel, text=" Terminal ", bg="black", fg="#00ff00",
            font=("Segoe UI", 10, "bold")
        )
        self.terminal = tk.Text(
            marco, bg="black", fg="#00ff00", font=MONO, bd=0, padx=10,
            pady=8, state="disabled", height=10
        )
        self.terminal.pack(fill="both", expand=True)
        fila = tk.Frame(marco, bg="black")
        fila.pack(fill="x", padx=8, pady=6)
        self.aviso = tk.Label(
            fila, bg="black", fg=AMARILLO, font=("Segoe UI", 10, "bold")
        )
        self.aviso.pack(anchor="w")
        self.entrada = tk.Entry(
            fila, bg="#0b1220", fg="#00ff00", insertbackground="#00ff00",
            disabledbackground="#111", font=MONO, state="disabled", bd=0
        )
        self.entrada.pack(fill="x", ipady=5)
        self.entrada.bind("<Return>", self.enviar)
        panel.add(marco, stretch="always", minsize=150)

    # ------------------------------------------------------------------ lógica
    def mostrar(self, nombre):
        for clave, boton in self.botones.items():
            boton.config(bg=RESALTE if clave == nombre else MENU)
        if nombre == "Inicio":
            self.inicio.tkraise()
            return
        self.tarea = nombre
        self.titulo.config(text=nombre.upper())
        self.vista.tkraise()
        self.cargar(nombre, self.selector.get())

    def cargar(self, tarea, estudiante):
        """Carga el código del estudiante y limpia la terminal."""
        self.detener()
        self.id_visible = -1  # Oculta lo que aún escriba el programa previo
        self.codigo_actual = DATOS.get(tarea, {}).get(estudiante, PENDIENTE)
        poner(self.codigo, self.codigo_actual)
        poner(
            self.terminal,
            f"{tarea} - {estudiante}\n"
            "Presione ▶ Ejecutar para correr el programa.\n\n"
        )

    def escribir(self, texto):
        self.terminal.config(state="normal")
        self.terminal.insert("end", texto)
        self.terminal.see("end")
        self.terminal.config(state="disabled")

    def ejecutar(self):
        if self.corriendo:
            return
        self.detenido = False
        poner(self.terminal, "")
        self.iniciar()

    def iniciar(self):
        """Lanza una vuelta del programa; también la usa el bucle."""
        if self.corriendo or self.detenido:
            return
        while not self.cola_entrada.empty():
            self.cola_entrada.get_nowait()
        self.id_ejecucion += 1
        self.id_visible = self.id_ejecucion
        self.corriendo = True
        self.uso_input = False
        self.btn_run.config(state="disabled")
        threading.Thread(
            target=self._correr,
            args=(self.codigo_actual, self.id_ejecucion),
            daemon=True
        ).start()

    def _correr(self, codigo, id_ejecucion):
        """Hilo: ejecuta el código con print() e input() redirigidos."""
        salida = Salida(self.cola_salida, id_ejecucion)

        def pedir(prompt=""):
            """input() del programa: pide el dato en la terminal."""
            self.cola_salida.put((id_ejecucion, "pedir", str(prompt)))
            valor = self.cola_entrada.get()
            if valor is None:
                raise SystemExit
            return valor

        try:
            with contextlib.redirect_stdout(salida):
                exec(
                    compile(codigo, "estudiante.py", "exec"),
                    {"input": pedir, "__name__": "__main__"}
                )
        except SystemExit:
            pass
        except Exception as error:  # Se informa cualquier fallo del código
            salida.write(f"\n⚠ Error: {type(error).__name__}: {error}\n")
        self.cola_salida.put((id_ejecucion, "fin", None))

    def _procesar_salida(self):
        """Hilo principal: muestra en pantalla lo que envía el programa."""
        while not self.cola_salida.empty():
            id_ejecucion, tipo, dato = self.cola_salida.get_nowait()
            visible = id_ejecucion == self.id_visible
            if tipo == "fin" and id_ejecucion == self.id_ejecucion:
                self.fin(visible)
            elif visible and tipo == "texto":
                self.escribir(dato)
            elif visible and tipo == "pedir":
                self.esperar(dato)
        self.after(INTERVALO_SALIDA_MS, self._procesar_salida)

    def esperar(self, prompt):
        self.uso_input = True
        self.escribir(prompt)
        self.aviso.config(
            text="⌨  El programa espera un dato: escríbalo abajo y pulse "
                 "Enter"
        )
        self.entrada.config(state="normal")
        self.entrada.focus_set()

    def enviar(self, _evento=None):
        if str(self.entrada["state"]) == "disabled":
            return
        valor = self.entrada.get()
        self.entrada.delete(0, "end")
        self.entrada.config(state="disabled")
        self.aviso.config(text="")
        self.escribir(valor + "\n")
        self.cola_entrada.put(valor)

    def detener(self):
        """Pide al programa en curso que termine."""
        self.detenido = True
        self.entrada.config(state="disabled")
        if self.corriendo:
            self.cola_entrada.put(None)

    def detener_desde_boton(self):
        """Botón Detener: corta la salida en pantalla de inmediato.

        Si el programa está en pleno cálculo (sin pedir datos), termina
        en segundo plano y lo que imprima ya no se muestra.
        """
        self.detenido = True  # Corta también el bucle entre vueltas
        if not self.corriendo:
            return
        self.detener()
        self.id_visible = -1
        self.aviso.config(text="")
        self.escribir("\n[Ejecución detenida]\n")

    def fin(self, visible):
        self.corriendo = False
        self.btn_run.config(state="normal")
        self.entrada.config(state="disabled")
        if not visible:
            return
        self.aviso.config(text="")
        self.escribir("\n[Programa finalizado]\n")
        if self.bucle.get() and not self.detenido and self.uso_input:
            self.escribir("\n──────── Nueva ejecución ────────\n\n")
            self.after(400, self.iniciar)


if __name__ == "__main__":
    App().mainloop()
