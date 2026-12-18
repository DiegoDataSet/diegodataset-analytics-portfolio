import sqlite3

# 1. Creamos la base SQLite en memoria y cargamos ventas
con = sqlite3.connect(":memory:")
cur = con.cursor()

cur.executescript("""
CREATE TABLE ventas (
    categoria TEXT, producto TEXT, monto REAL
);

INSERT INTO ventas VALUES
    ('Perifericos', 'Mouse Pro', 120000),
    ('Perifericos', 'Mouse Pro', 80000),
    ('Perifericos', 'Teclado RGB', 150000),
    ('Perifericos', 'Pad XL', 45000),
    ('Audio', 'Microfono USB', 180000),
    ('Audio', 'Microfono USB', 90000),
    ('Audio', 'Auricular BT', 110000),
    ('Audio', 'Parlante Mini', 60000);
""")

# 2. Ranking de productos dentro de cada categoría
query = """
SELECT
    categoria,
    producto,
    SUM(monto) AS total,
    RANK() OVER (
        PARTITION BY categoria
        ORDER BY SUM(monto) DESC
    ) AS puesto
FROM ventas
GROUP BY categoria, producto
ORDER BY categoria, puesto;
"""

print("RANKING POR CATEGORÍA:")
for cat, prod, total, puesto in cur.execute(query):
    print(
        f"{cat:<11} | #{puesto} {prod:<13} | "
        f"${total:>7,.0f}"
    )

con.close()