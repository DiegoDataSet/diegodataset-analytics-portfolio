import sqlite3

# 1. Creamos la base SQLite en memoria y cargamos datos
con = sqlite3.connect(":memory:")
cur = con.cursor()

cur.executescript("""
CREATE TABLE clientes (id_cli INT, nombre TEXT);
CREATE TABLE ventas (
    id_v INT, id_cli INT, fecha TEXT, monto REAL
);

INSERT INTO clientes VALUES
    (1, 'Juan Perez'), (2, 'Maria Gomez'),
    (3, 'Carlos Ruiz'), (4, 'Ana Lopez'),
    (5, 'Laura Diaz');

INSERT INTO ventas VALUES
    (101, 1, '2026-10-15', 85000),
    (102, 1, '2026-12-05', 95000),
    (103, 2, '2026-11-10', 120000),
    (104, 3, '2026-10-08', 210000),
    (105, 4, '2026-12-10', 60000),
    (106, 2, '2026-12-11', 75000);
""")

# 2. Consulta SQL: clientes sin compras en diciembre
query = """
SELECT
    c.nombre,
    COUNT(v.id_v) AS compras,
    COALESCE(SUM(v.monto), 0) AS total,
    COALESCE(MAX(v.fecha), 'Sin compras') AS ultima
FROM clientes c
LEFT JOIN ventas v ON c.id_cli = v.id_cli
GROUP BY c.id_cli, c.nombre
HAVING MAX(v.fecha) < '2026-12-01'
    OR MAX(v.fecha) IS NULL
ORDER BY total DESC;
"""

print("CLIENTES A RECUPERAR:")
for nombre, compras, total, ultima in cur.execute(query):
    print(
        f"{nombre:<12} | {compras} comp. | "
        f"${total:>7,.0f} | {ultima}"
    )

con.close()