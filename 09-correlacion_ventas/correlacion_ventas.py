import pandas as pd

# 1. Cargamos las métricas diarias del negocio
df = pd.read_csv("marketing_ventas.csv")

# 2. Calculamos la matriz de correlación (Pearson)
columnas = ["inversion_ads", "visitas_web", "likes_ig", "ventas"]
matriz = df[columnas].corr()

# 3. Ordenamos qué variable se relaciona más con las ventas
ranking = matriz["ventas"].sort_values(ascending=False)

print("CORRELACIÓN CON LAS VENTAS (-1 a +1):")
for variable, valor in ranking.items():
    if variable != "ventas":
        print(f" - {variable:<15}: {valor:+.2f}")