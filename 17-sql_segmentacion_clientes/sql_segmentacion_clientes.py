import sqlite3

# 1. Creamos la base SQLite en memoria y cargamos datos
con = sqlite3.connect(":memory:")
cur = con.cursor()

cur.executescript("""
CREATE TABLE clientes (id_cli INT, nombre TEXT);
CREATE TABLE ventas (id_v INT, id_cli INT, monto REAL);

INSERT INTO clientes VALUES
    (1, 'Distribuidora Norte'), (2, 'Comercio Sur'),
    (3, 'Tienda Oeste'), (4, 'Mayorista Centro'),
    (5, 'Kiosco Ruta');

INSERT INTO ventas VALUES
    (1, 1, 320000), (2, 1, 250000),
    (3, 2, 140000), (4, 2, 95000),
    (5, 3, 65000),  (6, 4, 510000);
""")

# 2. Segmentamos clientes según su gasto acumulado
query = """
SELECT
    c.nombre,
    COALESCE(SUM(v.monto), 0) AS total,
    CASE
        WHEN COALESCE(SUM(v.monto), 0) >= 500000 THEN 'Oro'
        WHEN COALESCE(SUM(v.monto), 0) >= 150000 THEN 'Plata'
        ELSE 'Bronce'
    END AS nivel
FROM clientes c
LEFT JOIN ventas v ON c.id_cli = v.id_cli
GROUP BY c.id_cli, c.nombre
ORDER BY total DESC;
"""

print("CARTERA SEGMENTADA:")
for nombre, total, nivel in cur.execute(query):
    print(f"{nivel:<6} | {nombre:<19} | ${total:>8,.0f}")

con.close()