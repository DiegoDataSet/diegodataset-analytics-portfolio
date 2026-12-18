import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

# 1. Cargamos las ventas diarias y ordenamos por fecha
df = pd.read_csv("ventas_diarias_promo.csv")
df["fecha"] = pd.to_datetime(df["fecha"])
df = df.sort_values("fecha")

# 2. Calculamos la media móvil de 7 días (tendencia)
df["media_7d"] = df["ventas"].rolling(7, min_periods=1).mean()

# 3. Graficamos ruido diario vs. tendencia suavizada
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(
    df["fecha"], df["ventas"],
    color="#94a3b8", alpha=0.5, lw=1.5,
    marker="o", markersize=4, label="Venta diaria (ruido)"
)
ax.plot(
    df["fecha"], df["media_7d"],
    color="#2364ff", lw=2.8, label="Media móvil 7 días"
)

# 4. Marcamos el inicio de la campaña con una anotación
fecha_promo = pd.to_datetime("2026-12-11")
ax.axvline(fecha_promo, color="#ff7a1a", ls="--", lw=1.6)
ax.annotate(
    "Inicio Promo",
    xy=(fecha_promo, 68000),
    xytext=(pd.to_datetime("2026-12-06"), 86000),
    arrowprops=dict(arrowstyle="->", color="#ff7a1a", lw=1.5),
    color="#ff7a1a", fontweight="bold"
)

# 5. Limpiamos el diseño y exportamos en alta calidad
ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", ls=":", alpha=0.5)
ax.set_title("Ventas Diarias vs. Tendencia Real", fontweight="bold")
ax.legend(frameon=False, loc="upper left")

plt.tight_layout()
plt.savefig("tendencia_ventas.png", dpi=300)
print("Gráfico guardado como tendencia_ventas.png")