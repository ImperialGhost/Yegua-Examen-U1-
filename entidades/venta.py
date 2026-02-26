from entidades.articulos import Articulo


class Venta:
    def __init__(self, num_venta: int,articulos: list[Articulo]):
        self.num_venta = num_venta
        self.articulos = articulos

    def calcularVenta(self) -> float:
        total = 0
        for i in self.articulos:
            total += (i.precio*i.cantidad)

        return total