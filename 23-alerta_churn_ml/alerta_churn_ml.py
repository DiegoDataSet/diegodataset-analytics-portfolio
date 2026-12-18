import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# 1. Cargamos el historial de comportamiento
df = pd.read_csv("clientes_churn.csv")
cols = ["dias_sin_comprar", "compras_trim", "reclamos"]
X = df[cols]
y = df["abandono"]

# 2. Separamos entrenamiento y prueba estratificada
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# 3. Entrenamos el modelo de Regresión Logística
modelo = LogisticRegression()
modelo.fit(X_train, y_train)
precision = modelo.score(X_test, y_test) * 100
print(f"Precisión en prueba: {precision:.0f}%\n")

# 4. Evaluamos riesgo de fuga en clientes activos
activos = pd.DataFrame({
    "cliente": [
        "Comercio Delta",
        "Tienda Gamma",
        "Mayorista Alpha"
    ],
    "dias_sin_comprar": [78, 45, 10],
    "compras_trim": [1, 2, 6],
    "reclamos": [3, 1, 0]
})

probs = modelo.predict_proba(activos[cols])[:, 1]
activos["riesgo_pct"] = (probs * 100).round(1)

for _, r in activos.iterrows():
    nivel = (
        "ALTO" if r["riesgo_pct"] >= 70
        else "MEDIO" if r["riesgo_pct"] >= 35
        else "BAJO"
    )
    print(
        f"{r['cliente']:<15} | Riesgo: "
        f"{r['riesgo_pct']:>5}% ({nivel})"
    )