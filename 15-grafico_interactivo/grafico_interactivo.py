import pandas as pd
import plotly.express as px

# 1. Cargamos el catálogo de productos
df = pd.read_csv("catalogo_productos.csv")

# 2. Creamos gráfico de burbujas interactivo
fig = px.scatter(
    df,
    x="precio",
    y="unidades",
    size="margen_pct",
    color="categoria",
    hover_name="producto",
    size_max=45,
    title="Mapa Interactivo: Precio, Volumen y Margen (%)",
    labels={
        "precio": "Precio unitario ($)",
        "unidades": "Unidades vendidas",
        "margen_pct": "Margen (%)",
        "categoria": "Categoría"
    }
)

# 3. Exportamos a archivo HTML autónomo
fig.update_layout(template="plotly_white")
fig.write_html("mapa_productos.html")
print("Reporte guardado como mapa_productos.html")