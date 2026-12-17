from .modelos import Producto, Pedido, EntregaLocal, RecogerEnTienda
from .servicios import Catalogo, Tienda


def ejecutar():
    producto = Producto("Cuaderno", 45)
    print(producto)
    producto.precio = 50
    # Polimorfismo: se llama al mismo método en dos clases diferentes.
    for entrega in [EntregaLocal(), RecogerEnTienda()]:
        pedido = Pedido(producto, 2, entrega)
        print(f"{type(entrega).__name__}: total ${pedido.total():.2f}")
    tienda = Tienda(Catalogo({"cuaderno": producto.precio}))
    print(f"Total con IVA de 2 cuadernos: ${tienda.total_con_iva('cuaderno', 2):.2f}")


if __name__ == "__main__":
    ejecutar()
