from datetime import datetime
import pandas as pd
import requests

# 1. Cargamos nuestro catálogo y registramos fecha y hora
catalogo = pd.read_csv("productos_monitorear.csv")
fecha_hoy = datetime.now().strftime("%Y-%m-%d %H:%M")
resultados = []

# 2. Consultamos el precio de la competencia producto por producto
for _, fila in catalogo.iterrows():
    url = f"https://dummyjson.com/products/{fila['id_externo']}"
    try:
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
        precio_comp = float(resp.json()["price"])
        dif = round(fila["mi_precio"] - precio_comp, 2)
        estado = "Más caros" if dif > 0 else "Competitivos"
    except requests.exceptions.RequestException:
        precio_comp = None
        dif = None
        estado = "Error / No disponible"

    resultados.append({
        "fecha": fecha_hoy,
        "producto": fila["producto_local"],
        "mi_precio": fila["mi_precio"],
        "precio_competencia": precio_comp,
        "diferencia": dif,
        "estado": estado
    })

# 3. Exportamos el reporte comparado a Excel
df_final = pd.DataFrame(resultados)
df_final.to_excel("monitor_precios.xlsx", index=False)
print(df_final[["producto", "mi_precio", "precio_competencia", "estado"]].to_string(index=False))