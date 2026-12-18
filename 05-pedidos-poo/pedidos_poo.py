import csv


class Pedido:
    def __init__(self, id_pedido, cliente, subtotal, es_recurrente):
        self.id_pedido = id_pedido
        self.cliente = cliente
        self.subtotal = float(subtotal)
        self.es_recurrente = es_recurrente == "True"

    def obtener_descuento(self):
        if self.es_recurrente and self.subtotal >= 100000:
            return 0.15
        if self.es_recurrente or self.subtotal >= 150000:
            return 0.10
        return 0.0

    def total_final(self):
        return round(self.subtotal * (1 - self.obtener_descuento()), 2)

    def resumen(self):
        dto = int(self.obtener_descuento() * 100)
        total = self.total_final()
        return f"{self.id_pedido} | {self.cliente:<14} | Dto {dto:>2}% | ${total:,.2f}"


with open("pedidos_clientes.csv", encoding="utf-8") as archivo:
    pedidos = [Pedido(**fila) for fila in csv.DictReader(archivo)]

for p in pedidos:
    print(p.resumen())

total_general = sum(p.total_final() for p in pedidos)
print(f"\nTotal neto a cobrar: ${total_general:,.2f}")