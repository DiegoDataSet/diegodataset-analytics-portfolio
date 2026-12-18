import pandas as pd

# 1. Cargamos el archivo con datos sucios
df = pd.read_csv("ventas_sucursal.csv")

# 2. Eliminamos filas duplicadas y ventas sin monto
df = df.drop_duplicates().dropna(subset=["monto"])

# 3. Normalizamos nombres (sin espacios extra y en formato Título) y fechas
df["cliente"] = df["cliente"].str.strip().str.title()
df["fecha"] = pd.to_datetime(df["fecha"], dayfirst=True, errors="coerce")

# 4. Limpiamos el formato moneda argentina ("$12.500,50" -> 12500.50)
df["monto"] = (
    df["monto"].astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(".", "", regex=False)
    .str.replace(",", ".", regex=False)
    .astype(float)
)

# 5. Exportamos el Excel limpio y mostramos el resumen
df.to_excel("ventas_limpias.xlsx", index=False)
print(f"Listo: {len(df)} ventas válidas | Total: ${df['monto'].sum():,.2f}")