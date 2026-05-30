# main.py
# Programa principal
# Concesionario - Victor Gil

from funciones_vehiculos import (buscar_por_marca as buscar_por_marca,
                                mostrar_vehiculo as mostrar_vehiculo, 
                                total_inventario as total_inventario, 
                                buscar_disponibles as buscar_disponibles)

inventario = [
    {"marca": "Toyota",    "modelo": "Corolla", "año": 2020, "color": "Rojo",   "km": 15000, "precio": 20000.00, "disponible": True},
    {"marca": "Ford",      "modelo": "F-150",   "año": 2019, "color": "Negro",  "km": 32000, "precio": 35000.00, "disponible": True},
    {"marca": "Chevrolet", "modelo": "Spark",   "año": 2021, "color": "Blanco", "km": 8000,  "precio": 15000.00, "disponible": False},
]

print("=== INVENTARIO DE VEHÍCULOS ===")
for v in inventario:
    mostrar_vehiculo(v)

total_inventario(inventario)
buscar_por_marca(inventario, "Toyota")
buscar_disponibles(inventario)
