from entidades.articulos import Articulo
from entidades.venta import Venta

art_1 = Articulo("Clavo", "De titanio", 12.5, 5)
art_2 = Articulo("Pan Blanco","Pan Bimbo blanco",65.6,1)
art_3 = Articulo("Chorizo","Chorizo de cerdo",22.90,3)

articulos = [art_1,art_2,art_3]

venta = Venta(1, articulos)

precio_total = venta.calcularVenta()

for i in venta.articulos:
    print(f"Nombre articulo: {i.nombre} cantidad: {i.cantidad} precio por unidad: {i.precio}")

print(f"El total de tu venta fue de: {precio_total}")
