# funciones_vehiculos.py
# Módulo de funciones para vehículos
# Concesionario - Victor Gil

def mostrar_vehiculo(v):
    print("=" * 35)
    print(f"  {v['marca']} {v['modelo']} ({v['año']})")
    print(f"  Color:  {v['color']}")
    print(f"  Km:     {v['km']:,}")
    print(f"  Precio: ${v['precio']:,.2f}")
    print(f"  Estado: {'Disponible' if v['disponible'] else 'Vendido'}")

def total_inventario(inventario):
    print("=" * 35)
    print(f"  Total vehículos: {len(inventario)}")


def buscar_por_marca(inventario, marca):
    print(f"\n=== BÚSQUEDA: {marca.upper()} ===")
    encontrados = 0
    for v in inventario:
        if v['marca'].lower() == marca.lower():
            mostrar_vehiculo(v)
            encontrados += 1
    if encontrados == 0:
        print(f"  No se encontraron vehículos de la marca {marca}")
    print(f"  Encontrados: {encontrados}")

def buscar_por_marca(inventario, marca):
    print(f"\n=== BÚSQUEDA: {marca.upper()} ===")
    encontrados = 0
    for v in inventario:
        if v['marca'].lower() == marca.lower():
            mostrar_vehiculo(v)
            encontrados += 1
    if encontrados == 0:
        print(f"  No se encontraron vehículos de la marca {marca}")
    print(f"  Encontrados: {encontrados}")

def buscar_disponibles(inventario):
    print("\n=== VEHÍCULOS DISPONIBLES ===")
    disponibles = 0
    for v in inventario:
        if v['disponible']:
            mostrar_vehiculo(v)
            disponibles += 1
    if disponibles == 0:
        print("  No hay vehículos disponibles")
    print(f"  Total disponibles: {disponibles}")
    