peliculas = [
    ("rapidos y furiosos", "Acción", 180),
    ("kung fu panda", "Animación", 100),
    ("chucky", "Terror", 112),
    ("matrix", "Ciencia Ficción", 169)
]
precios = {
    "general": 12000,
    "preferencial": 20000,
    "estudiante": 8000
}
compras = []
print("Películas disponibles:")
for i in range(len(peliculas)):
    print(f"{i+1}. {peliculas[i][0]},{peliculas[i][1]},{peliculas[i][2]} min")
print("Tipos de boleta:")
for tipo in precios:
    print(f"  {tipo}: ${precios[tipo]:,}")
try:
    opcion = int(input("Elige el número de la película: "))
    tipo = input("Elige el tipo de boleta en minusculas(general/preferencial/estudiante): ")
    cantidad = int(input("¿Cuántas boletas quieres?: "))
    if opcion < 1 or opcion > len(peliculas):
        print("Película no válida.")
    elif tipo not in precios:
        print("Tipo de boleta no válido.")
    elif cantidad <= 0:
        print("La cantidad debe ser mayor a 0.")
    else:
        pelicula = peliculas[opcion - 1]
        total = precios[tipo] * cantidad
        compras.append({
            "pelicula": pelicula[0],
            "tipo": tipo,
            "cantidad": cantidad,
            "total": total
        })
        print("RESUMEN DE LA COMPRA")
        print(f"Película: {pelicula[0]}")
        print(f"Género: {pelicula[1]}")
        print(f"Duración: {pelicula[2]} min")
        print(f"Tipo: {tipo}")
        print(f"Cantidad: {cantidad}")
        print(f"Total: ${total:,}")
        print("Compra exitosa")

except ValueError:
    print("Error: ingresa solo números donde corresponde.")