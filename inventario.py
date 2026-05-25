# inventario de vehiculos
# concesionario - Victor Gil

def mostrar_vehiculo(v):
    print('=' * 35)
    print(f" {v['marca']} {v['modelo']} ({v['año']})")
    print(f" Color: {v['color']}") 
    print(f" Precio: ${v['precio']:,.2f}")
    print(f" km: {v['km']}")
    print(f" estado: {'Disponible' if v['disponible'] else 'Vendido'}")

Inventario = [
    {"marca": "Toyota",   "modelo": "Corolla", "año": 2020, "color": "Rojo",   "km": 15000, "precio": 20000.00, "disponible": True},
    {"marca": "Ford",     "modelo": "F-150",   "año": 2019, "color": "Negro",  "km": 32000, "precio": 35000.00, "disponible": True},
    {"marca": "Chevrolet","modelo": "Spark",   "año": 2021, "color": "Blanco", "km": 8000,  "precio": 15000.00, "disponible": False},
]

print("Inventario de Vehículos:")
for v in Inventario:
    mostrar_vehiculo(v)

print('=' * 35)
print(f"Total de vehículos: {len(Inventario)}")
