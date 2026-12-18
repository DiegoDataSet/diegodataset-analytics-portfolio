import pandas as pd
from scipy import stats

# 1. Cargamos los resultados del experimento A/B
df = pd.read_csv("test_ab_landing.csv")

grupo_a = df[df["version"] == "Version_A"]["venta"]
grupo_b = df[df["version"] == "Version_B"]["venta"]

# 2. Ejecutamos el Test t de Student (dos muestras)
t_stat, p_valor = stats.ttest_ind(grupo_b, grupo_a)

print(f"Promedio Versión A: ${grupo_a.mean():,.2f}")
print(f"Promedio Versión B: ${grupo_b.mean():,.2f}")
print(f"Valor p (p-value):  {p_valor:.4f}\n")

# 3. Evaluamos significancia estadística (umbral 0.05)
if p_valor < 0.05:
    print("DECISIÓN: Diferencia real (no es azar).")
    print("Conviene activar la Versión B.")
else:
    print("DECISIÓN: Sin evidencia suficiente (azar).")