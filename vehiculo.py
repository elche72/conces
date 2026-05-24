# mi primer modelo de vehiculo
# concecionario Victor Gil

Vehiculo = {
    "marca": "Toyota",
    "modelo": "Corolla",
    "año": 2020,
    "color": "Rojo",
    "kilometraje": 15000,
    "precio": 20000,
    "disponible": True
}
print("Información del vehículo:")
print(f"Marca:       {Vehiculo['marca']}")
print(f"Modelo:      {Vehiculo['modelo']}")
print(f"Año:         {Vehiculo['año']}")
print(f"Color:       {Vehiculo['color']}")
print(f"Kilometraje: {Vehiculo['kilometraje']} km")
print(f"Precio: $    {Vehiculo['precio']}")
print(f"Disponible:  {'Sí' if Vehiculo['disponible'] else 'No'}")
