import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# 1. Cargamos los datos y ordenamos los días de la semana
df = pd.read_csv("ventas_horarios.csv")
orden_dias = [
    "Lunes", "Martes", "Miercoles",
    "Jueves", "Viernes", "Sabado", "Domingo"
]
df["dia"] = pd.Categorical(
    df["dia"], categories=orden_dias, ordered=True
)

# 2. Creamos la matriz de horarios vs. días (en miles $)
df["ventas_k"] = df["ventas"] / 1000
tabla = df.pivot_table(
    index="franja",
    columns="dia",
    values="ventas_k",
    aggfunc="sum",
    fill_value=0,
    observed=False
)

# 3. Dibujamos el mapa de calor con Seaborn
fig, ax = plt.subplots(figsize=(8.5, 4.8))
sns.heatmap(
    tabla,
    annot=True,
    fmt=".0f",
    cmap="Blues",
    cbar_kws={"label": "Ventas (en miles $)"},
    linewidths=1,
    ax=ax
)

ax.set_title(
    "Mapa de Calor: Ventas por Día y Horario ($k)",
    fontweight="bold", pad=12
)
ax.set_xlabel("")
ax.set_ylabel("Franja horaria")
plt.yticks(rotation=0)

plt.tight_layout()
plt.savefig("heatmap_ventas.png", dpi=300)
print("Gráfico guardado como heatmap_ventas.png")