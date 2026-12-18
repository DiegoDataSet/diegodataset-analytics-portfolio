import pandas as pd

# 1. Cargamos el historial de tiempos de entrega
df = pd.read_csv("entregas_proveedores.csv")

# 2. Calculamos promedio, desviación estándar y extremos
resumen = df.groupby("proveedor", as_index=False).agg(
    entregas=("dias_entrega", "count"),
    promedio=("dias_entrega", "mean"),
    desv_std=("dias_entrega", "std"),
    min_dias=("dias_entrega", "min"),
    max_dias=("dias_entrega", "max")
)

# 3. Calculamos el Coeficiente de Variación (%)
cv = (resumen["desv_std"] / resumen["promedio"]) * 100
resumen["cv_pct"] = cv

print(resumen.round(2).to_string(index=False))