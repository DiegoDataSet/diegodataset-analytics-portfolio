import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# 1. Cargamos frecuencia y gasto promedio por cliente
df = pd.read_csv("clientes_clustering.csv")
features = df[["compras_mes", "gasto_promedio"]]

# 2. Escalamos variables (necesario antes de K-Means)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(features)

# 3. Entrenamos K-Means para descubrir 3 perfiles
kmeans = KMeans(
    n_clusters=3, random_state=42, n_init=10
)
df["cluster"] = kmeans.fit_predict(X_scaled)

# 4. Etiquetamos cada grupo según su gasto medio
orden = (
    df.groupby("cluster")["gasto_promedio"]
    .mean()
    .sort_values()
    .index
)
nombres = ["Ocasional", "Recurrente", "VIP"]
mapa = dict(zip(orden, nombres))
df["segmento"] = df["cluster"].map(mapa)

# 5. Mostramos el perfil promedio de cada segmento
resumen = df.groupby("segmento", as_index=False).agg(
    clientes=("cliente", "count"),
    compras_prom=("compras_mes", "mean"),
    ticket_prom=("gasto_promedio", "mean")
).sort_values("ticket_prom", ascending=False)

print(resumen.to_string(index=False))