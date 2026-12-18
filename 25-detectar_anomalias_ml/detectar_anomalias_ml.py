import pandas as pd
from sklearn.ensemble import IsolationForest

# 1. Cargamos los movimientos administrativos
df = pd.read_csv("auditoria_movimientos.csv")
cols = ["monto", "hora"]

# 2. Entrenamos Isolation Forest (no supervisado)
modelo = IsolationForest(
    contamination=0.13, random_state=42
)
df["estado"] = modelo.fit_predict(df[cols])

# 3. Filtramos los registros marcados como anomalía (-1)
anomalias = df[df["estado"] == -1]

print(f"Total analizados: {len(df)} movimientos")
print(f"Anomalías detectadas: {len(anomalias)}\n")
for _, r in anomalias.iterrows():
    print(
        f"ALERTA -> {r['id_mov']} | {r['concepto']:<20} | "
        f"${r['monto']:>7,.0f} ({r['hora']:02d}:00 hs)"
    )