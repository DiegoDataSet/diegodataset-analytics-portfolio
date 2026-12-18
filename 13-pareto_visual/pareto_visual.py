import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import pandas as pd

# 1. Cargamos y ordenamos los motivos de mayor a menor
df = pd.read_csv("reclamos_clientes.csv")
df = df.sort_values("cantidad", ascending=False)
df["pct_acum"] = (
    df["cantidad"].cumsum() / df["cantidad"].sum() * 100
)

# 2. Creamos barras en eje izquierdo (cantidad)
fig, ax1 = plt.subplots(figsize=(8, 4.8))
colores = [
    "#2364ff" if p <= 80 else "#94a3b8"
    for p in df["pct_acum"]
]
ax1.bar(df["motivo"], df["cantidad"], color=colores)
ax1.set_ylabel("Cantidad de reclamos")
ax1.tick_params(axis="x", rotation=20)
ax1.spines["top"].set_visible(False)

# 3. Creamos eje derecho para la curva acumulada (%)
ax2 = ax1.twinx()
ax2.plot(
    df["motivo"], df["pct_acum"],
    color="#ff7a1a", marker="o", lw=2.5
)
ax2.axhline(80, color="#ff7a1a", ls="--", lw=1.3)
ax2.set_ylim(0, 105)
ax2.yaxis.set_major_formatter(mtick.PercentFormatter())
ax2.spines["top"].set_visible(False)

ax1.set_title("Pareto de Reclamos (Regla 80/20)", fontweight="bold")
plt.tight_layout()
plt.savefig("pareto_reclamos.png", dpi=300)
print("Gráfico guardado como pareto_reclamos.png")