"""Variables, estructuras de datos, operadores, condiciones y ciclos."""

def ejecutar():
    estudiante = "Erick Garibaldi"          # str
    unidades = 2                            # int
    descuento = 0.10                        # float
    tienda_abierta = True                   # bool
    horario = (9, 18)                       # tuple
    categorias = {"papelería", "accesorios"} # set

    # Una lista de diccionarios representa un catálogo sencillo.
    productos = [
        {"nombre": "Cuaderno", "precio": 45, "disponible": True},
        {"nombre": "Mochila", "precio": 350, "disponible": False},
        {"nombre": "Bolígrafo", "precio": 15, "disponible": True},
    ]
    print(f"Práctica de {estudiante}")
    print(f"Horario: {horario[0]}:00 a {horario[1]}:00")
    print("Categorías:", ", ".join(sorted(categorias)))
    mensaje = "Abierta" if tienda_abierta else "Cerrada"
    print(f"Tienda: {mensaje}")
    print("\nProductos disponibles:")
    for producto in productos:
        if producto["disponible"] and tienda_abierta:
            print(f"- {producto['nombre']}: ${producto['precio']:.2f}")

    costo = productos[0]["precio"] * unidades
    total = costo * (1 - descuento)
    print(f"{unidades} cuadernos con 10% de descuento: ${total:.2f}")


if __name__ == "__main__":
    ejecutar()
