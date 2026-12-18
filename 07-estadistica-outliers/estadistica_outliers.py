import pandas as pd

# 1. Cargamos el historial de tickets de venta
df = pd.read_csv("tickets_ventas.csv")

# 2. Comparamos el promedio (media) contra la mediana real
media = df["ticket"].mean()
mediana = df["ticket"].median()

# 3. Calculamos cuartiles e IQR para detectar valores atípicos (outliers)
q1 = df["ticket"].quantile(0.25)
q3 = df["ticket"].quantile(0.75)
iqr = q3 - q1
limite_sup = q3 + 1.5 * iqr

outliers = df[df["ticket"] > limite_sup]

print(f"Ticket Promedio (engañoso): ${media:,.2f}")
print(f"Ticket Mediano (real):      ${mediana:,.2f}")
print(f"Límite normal superior:     ${limite_sup:,.2f}\n")
print("VENTAS ATÍPICAS DETECTADAS:")
print(outliers[["id_venta", "cliente", "ticket"]].to_string(index=False))