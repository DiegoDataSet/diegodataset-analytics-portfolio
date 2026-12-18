import pandas as pd

# 1. Cargamos ventas y tabla de costos por separado
ventas = pd.read_csv("ventas_mes.csv")
costos = pd.read_csv("costos_productos.csv")

# 2. Cruzamos ambas tablas por código de producto (SKU)
df = pd.merge(ventas, costos, on="sku", how="left")

# 3. Calculamos facturación y costos ocultos por venta
df["facturacion"] = df["cantidad"] * df["precio_venta_unit"]
df["costo_total"] = df["cantidad"] * (df["costo_unitario"] + df["envio_fijo"])
df["comision_total"] = df["facturacion"] * df["comision_pct"]
df["margen_neto"] = df["facturacion"] - df["costo_total"] - df["comision_total"]

# 4. Agrupamos por producto para ver la rentabilidad real
resumen = df.groupby("producto", as_index=False).agg(
    unidades=("cantidad", "sum"),
    facturacion=("facturacion", "sum"),
    margen_neto=("margen_neto", "sum")
)

# 5. Filtramos los que dan pérdida y exportamos el reporte
en_perdida = resumen[resumen["margen_neto"] < 0]
resumen.to_excel("rentabilidad_productos.xlsx", index=False)

print("ALERTA - PRODUCTOS EN PÉRDIDA:")
print(en_perdida.to_string(index=False))