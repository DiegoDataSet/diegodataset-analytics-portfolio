import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text

# 1. Cargamos el historial de consultas comerciales
df = pd.read_csv("consultas_comerciales.csv")
cols = ["presupuesto_k", "mensajes", "pidio_reunion"]
X = df[cols]
y = df["cerro"]

# 2. Entrenamos Árbol de Decisión (profundidad máx. 2)
arbol = DecisionTreeClassifier(
    max_depth=2, random_state=42
)
arbol.fit(X, y)

# 3. Extraemos las reglas que aprendió el modelo
print("REGLAS APRENDIDAS POR EL MODELO:")
print(export_text(arbol, feature_names=cols))

# 4. Clasificamos consultas nuevas entrantes
nuevos = pd.DataFrame({
    "prospecto": ["Lead Alpha", "Lead Beta", "Lead Gamma"],
    "presupuesto_k": [320, 290, 85],
    "mensajes": [6, 2, 4],
    "pidio_reunion": [1, 0, 1]
})

nuevos["prioridad"] = arbol.predict(nuevos[cols])
print("PRIORIZACIÓN DE CONSULTAS:")
for _, r in nuevos.iterrows():
    etiqueta = (
        "ALTA (Cerrar)" if r["prioridad"] == 1
        else "BAJA (Nutrir)"
    )
    print(f"{r['prospecto']:<11} -> {etiqueta}")