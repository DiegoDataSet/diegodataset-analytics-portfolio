import sqlite3

# 1. Creamos la base SQLite en memoria y cargamos compras
con = sqlite3.connect(":memory:")
cur = con.cursor()

cur.executescript("""
CREATE TABLE compras (
    id_compra INT, cliente TEXT, fecha TEXT, monto REAL
);

INSERT INTO compras VALUES
    (1, 'Juan Perez',  '2026-10-01', 45000),
    (2, 'Juan Perez',  '2026-10-21', 48000),
    (3, 'Juan Perez',  '2026-11-14', 52000),
    (4, 'Maria Gomez', '2026-10-05', 90000),
    (5, 'Maria Gomez', '2026-11-04', 95000),
    (6, 'Maria Gomez', '2026-12-04', 92000),
    (7, 'Carlos Ruiz', '2026-10-10', 30000),
    (8, 'Carlos Ruiz', '2026-10-22', 32000),
    (9, 'Carlos Ruiz', '2026-11-05', 35000),
    (10, 'Ana Lopez',  '2026-11-15', 60000);
""")

# 2. Calculamos días entre compras usando CTE y LAG()
query = """
WITH historial AS (
    SELECT
        cliente,
        fecha,
        LAG(fecha) OVER (
            PARTITION BY cliente
            ORDER BY fecha
        ) AS fecha_ant
    FROM compras
)
SELECT
    cliente,
    COUNT(*) AS recompras,
    ROUND(AVG(
        julianday(fecha) - julianday(fecha_ant)
    ), 1) AS dias_prom
FROM historial
WHERE fecha_ant IS NOT NULL
GROUP BY cliente
ORDER BY dias_prom ASC;
"""

print("CICLO DE RECOMPRA POR CLIENTE:")
for cli, rec, dias in cur.execute(query):
    print(
        f"{cli:<12} | {rec} recompras | "
        f"cada {dias:>4} días"
    )

con.close()