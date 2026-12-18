import csv
import sqlite3
import matplotlib.pyplot as plt
import pandas as pd


# ETAPA 1: POO Y VALIDACIÓN DE DATOS CRUDOS
class Venta:
    def __init__(self, id_tx, fecha, id_cli, monto):
        cli = id_cli.strip().upper()
        if not cli:
            raise ValueError("Cliente vacío")
        limpio = (
            monto.replace("$", "")
            .replace(".", "")
            .replace(",", ".")
        )
        valor = float(limpio)
        if valor <= 0:
            raise ValueError("Monto inválido (<= 0)")

        self.id_tx = id_tx.strip()
        self.fecha = fecha.strip()
        self.id_cli = cli
        self.monto = valor


validas, rechazadas = [], []
with open("ventas_crudas.csv", encoding="utf-8") as f:
    for fila in csv.DictReader(f):
        try:
            validas.append(Venta(**fila))
        except ValueError as e:
            rechazadas.append((fila["id_tx"], str(e)))

# ETAPA 2: BASE SQLITE, DEDUPLICACIÓN Y LEFT JOIN
con = sqlite3.connect(":memory:")
cur = con.cursor()
cur.executescript("""
CREATE TABLE clientes (
    id_cli TEXT, cliente TEXT, rubro TEXT
);
CREATE TABLE ventas_brutas (
    id_tx TEXT, fecha TEXT, id_cli TEXT, monto REAL
);
""")

with open("clientes.csv", encoding="utf-8") as f:
    rows = [
        (r["id_cli"], r["cliente"], r["rubro"])
        for r in csv.DictReader(f)
    ]
    cur.executemany(
        "INSERT INTO clientes VALUES (?,?,?)", rows
    )

cur.executemany(
    "INSERT INTO ventas_brutas VALUES (?,?,?,?)",
    [(v.id_tx, v.fecha, v.id_cli, v.monto) for v in validas]
)

query = """
WITH unicas AS (
    SELECT
        id_cli, monto,
        ROW_NUMBER() OVER (
            PARTITION BY id_cli, fecha, monto
            ORDER BY id_tx
        ) AS rn
    FROM ventas_brutas
)
SELECT
    c.cliente,
    COUNT(u.monto) AS compras,
    COALESCE(SUM(u.monto), 0) AS total
FROM clientes c
LEFT JOIN unicas u
    ON c.id_cli = u.id_cli AND u.rn = 1
GROUP BY c.id_cli, c.cliente
ORDER BY total DESC;
"""
df = pd.read_sql_query(query, con)
con.close()

# ETAPA 3: ESTADÍSTICA APLICADA (SESGO Y PARETO 80/20)
media = df["total"].mean()
mediana = df["total"].median()
df["pct_acum"] = (
    df["total"].cumsum() / df["total"].sum() * 100
).round(1)
vip = df[df["pct_acum"] <= 80]

print(f"POO -> Válidas: {len(validas)} | Rechazadas: {len(rechazadas)}")
print(f"SQL -> Facturación neta real: ${df['total'].sum():,.0f}")
print(f"EST -> Media: ${media:,.0f} | Mediana: ${mediana:,.0f}")
print(f"VIP -> {len(vip)} de {len(df)} clientes generan el 80%\n")
print(df.to_string(index=False))

# ETAPA 4: VISUALIZACIÓN EJECUTIVA
df_plot = df.sort_values("total", ascending=True)
colores = [
    "#2364ff" if p <= 80 else "#94a3b8"
    for p in df_plot["pct_acum"]
]

fig, ax = plt.subplots(figsize=(8.5, 4.8))
barras = ax.barh(
    df_plot["cliente"], df_plot["total"],
    color=colores, height=0.55
)
ax.axvline(mediana, color="#ff7a1a", ls="--", lw=1.8)
ax.text(
    mediana + 8000, 0.2,
    f"Mediana: ${mediana/1000:.0f}k",
    color="#ff7a1a", fontweight="bold"
)

for b in barras:
    val = b.get_width()
    y = b.get_y() + b.get_height() / 2
    ax.text(val + 8000, y, f"${val:,.0f}", va="center")

ax.set_xlim(0, 510000)
ax.spines[["top", "right", "bottom"]].set_visible(False)
ax.xaxis.set_visible(False)
ax.set_title(
    "Facturación Real por Cliente (Azul = Top 80% Pareto)",
    fontweight="bold"
)
plt.tight_layout()
plt.savefig("reporte_integrador.png", dpi=300)