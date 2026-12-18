import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

# 1. Cargamos el historial semanal de campañas
df = pd.read_csv("historico_campanas.csv")
X = df[["inversion_ads"]]
y = df["ventas"]

# 2. Separamos pasado (entrenar) y futuro (evaluar)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

# 3. Entrenamos el modelo de Regresión Lineal
modelo = LinearRegression()
modelo.fit(X_train, y_train)

# 4. Medimos el error real en semanas no vistas
pred_test = modelo.predict(X_test)
mae = mean_absolute_error(y_test, pred_test)

# 5. Proyectamos ventas con $45.000 de pauta
nuevo_presupuesto = pd.DataFrame(
    {"inversion_ads": [45000]}
)
proyeccion = modelo.predict(nuevo_presupuesto)[0]

print(f"Base orgánica:     ${modelo.intercept_:,.0f}")
print(f"Retorno por $1:    ${modelo.coef_[0]:.2f}")
print(f"Error medio (MAE): ${mae:,.0f}\n")
print(f"Proyección ($45k): ${proyeccion:,.0f}")