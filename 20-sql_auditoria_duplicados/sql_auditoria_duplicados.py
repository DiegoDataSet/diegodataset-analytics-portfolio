import sqlite3

# 1. Creamos la base SQLite en memoria y cargamos cobros
con = sqlite3.connect(":memory:")
cur = con.cursor()

cur.executescript("""
CREATE TABLE cobros (
    id_cobro INT, cliente TEXT,
    fecha TEXT, monto REAL
);

INSERT INTO cobros VALUES
    (101, 'Comercio Norte', '2026-12-10', 85000),
    (102, 'Comercio Norte', '2026-12-10', 85000),
    (103, 'Estudio Sur',    '2026-12-11', 42000),
    (104, 'Taller Oeste',   '2026-12-12', 110000),
    (105, 'Taller Oeste',   '2026-12-12', 110000),
    (106, 'Taller Oeste',   '2026-12-12', 110000),
    (107, 'Tienda Centro',  '2026-12-13', 65000);
""")

# 2. Numeramos duplicados con ROW_NUMBER() y CTE
query = """
WITH numerados AS (
    SELECT
        id_cobro, cliente, fecha, monto,
        ROW_NUMBER() OVER (
            PARTITION BY cliente, fecha, monto
            ORDER BY id_cobro ASC
        ) AS fila
    FROM cobros
)
SELECT
    id_cobro, cliente, monto,
    CASE
        WHEN fila = 1 THEN 'Válido'
        ELSE 'Duplicado'
    END AS estado
FROM numerados
ORDER BY id_cobro;
"""

filas = cur.execute(query).fetchall()
bruto = sum(r[2] for r in filas)
limpio = sum(r[2] for r in filas if r[3] == "Válido")

for id_c, cli, monto, est in filas:
    print(
        f"#{id_c} | {cli:<14} | "
        f"${monto:>7,.0f} | {est}"
    )

print(f"\nTotal bruto:  ${bruto:,.0f}")
print(f"Total limpio: ${limpio:,.0f}")
con.close()