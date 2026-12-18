import matplotlib.pyplot as plt
import pandas as pd

# 1. Cargamos y ordenamos los canales de menor a mayor
df = pd.read_csv("ventas_canales.csv")
df = df.sort_values("ventas_mes", ascending=True)

meta = 350000
colores = [
    "#2364ff" if v >= meta else "#94a3b8"
    for v in df["ventas_mes"]
]

# 2. Creamos el gráfico de barras horizontales
fig, ax = plt.subplots(figsize=(8, 4.5))
barras = ax.barh(
    df["canal"], df["ventas_mes"],
    color=colores, height=0.55
)

# 3. Agregamos línea de meta y montos sobre cada barra
ax.axvline(meta, color="#ff7a1a", ls="--", lw=1.8)
ax.text(
    meta + 8000, 0.1, "Meta: $350k",
    color="#ff7a1a", fontweight="bold"
)

for b in barras:
    val = b.get_width()
    y = b.get_y() + b.get_height() / 2
    ax.text(val + 8000, y, f"${val:,.0f}", va="center")

# 4. Limpiamos bordes innecesarios y exportamos
ax.set_xlim(0, 610000)
ax.spines[["top", "right", "bottom"]].set_visible(False)
ax.xaxis.set_visible(False)
ax.set_title("Ventas por Canal vs. Meta Mensual", fontweight="bold")

plt.tight_layout()
plt.savefig("reporte_canales.png", dpi=300)
print("Gráfico guardado como reporte_canales.png")