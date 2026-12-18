import pandas as pd

# 1. Cargamos y ordenamos clientes de mayor a menor
df = pd.read_csv("ventas_clientes.csv")
df = df.sort_values("facturacion", ascending=False)

# 2. Calculamos el porcentaje acumulado de ingresos
total = df["facturacion"].sum()
acum = df["facturacion"].cumsum()
df["pct_acum"] = (acum / total * 100).round(2)

# 3. Filtramos el grupo vital que aporta el 80%
vip = df[df["pct_acum"] <= 80]
pct_cli = (len(vip) / len(df)) * 100

print(f"El {pct_cli:.0f}% de clientes ({len(vip)} de {len(df)})")
print("genera el 80% de tu facturación:\n")
print(vip[["cliente", "facturacion", "pct_acum"]].to_string(index=False))