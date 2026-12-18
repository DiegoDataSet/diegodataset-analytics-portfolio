import csv

class Transaccion:
    def __init__(self, id_tx, cliente, cantidad, monto):
        if not cliente or not cliente.strip():
            raise ValueError("Nombre de cliente vacío")
        if int(cantidad) <= 0:
            raise ValueError("Cantidad inválida (<= 0)")
        if float(monto) <= 0:
            raise ValueError("Monto negativo o cero")

        self.id_tx = id_tx
        self.cliente = cliente.strip().title()
        self.cantidad = int(cantidad)
        self.monto = float(monto)

validas, rechazadas = [], []

with open("transacciones_dia.csv", encoding="utf-8") as f:
    for fila in csv.DictReader(f):
        try:
            validas.append(Transaccion(**fila))
        except ValueError as e:
            rechazadas.append((fila["id_tx"], str(e)))

total = sum(t.monto for t in validas)
print(f"Válidas: {len(validas)} | Total: ${total:,.2f}")
print(f"Rechazadas: {len(rechazadas)}")
for id_tx, motivo in rechazadas:
    print(f" -> {id_tx}: {motivo}")