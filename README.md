# 📊 DiegoDataSet — Portfolio de Ciencia de Datos Aplicada a Negocios

> **Cuatro mundos, un dataset:** Datos, diseño, desarrollo y defensa digital.

Colección de **26 proyectos prácticos** orientados a problemas reales de comercios, pymes y operaciones digitales: limpieza de datos sucios, auditoría de rentabilidad y duplicados, visualización ejecutiva, consultas SQL analíticas y modelos predictivos con Machine Learning.

[![Python](https://img.shields.io/badge/Python-3.10+-2364ff?logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-ETL%20%26%20Análisis-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![SQLite](https://img.shields.io/badge/SQL-SQLite3-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Plotly](https://img.shields.io/badge/Visualización-Matplotlib%20|%20Seaborn%20|%20Plotly-16c8ff)](https://plotly.com/)

---

## 🚀 Proyecto Destacado (End-to-End)

### [`pipeline-integrador-ventas`](./pipeline-integrador-ventas)
Pipeline completo que conecta las cuatro etapas de un flujo real de Ciencia de Datos en un solo script (`pipeline_integrador.py`):

1. **Python + POO (`class Venta`):** Limpia formato moneda argentina, normaliza IDs y manda a cuarentena filas vacías o con importes inválidos (`<= 0`).
2. **SQL con SQLite:** Carga los datos en memoria, elimina cobros duplicados con `ROW_NUMBER() OVER` y cruza con la tabla maestra mediante `LEFT JOIN` y `COALESCE`.
3. **Estadística Aplicada:** Compara media vs. mediana para detectar sesgo y aísla a los clientes del top 80% (**Ley de Pareto**).
4. **Visualización Ejecutiva:** Exporta el reporte en alta resolución (`reporte_integrador.png`).

*Resultado en consola:* `11` transacciones válidas y `2` rechazadas → **$1.000.000** de facturación neta real · Media **$166.667** vs. Mediana **$89.000** · **2 de 6 clientes** concentran el **80%**.

![Reporte Ejecutivo del Pipeline Integrador](./pipeline-integrador-ventas/reporte_integrador.png)

---

## 🗂️ Índice completo de proyectos (26)

### Bloque 1 · Python, Automatización y POO
| Carpeta | Problema de negocio | Técnica / Librerías | Resultado clave |
| :--- | :--- | :--- | :--- |
| [`02-limpieza-ventas`](./02-limpieza-ventas) | Limpieza de ventas crudas con duplicados, nulos y moneda como texto | `pandas`, `openpyxl` | 11 ventas válidas · Total `$511.051` exportado a Excel |
| [`03-cruce-costos-ventas`](./03-cruce-costos-ventas) | Cruce relacional de ventas vs. costos, comisiones y envíos | `pd.merge`, `groupby` | Detecta producto estrella con `$375.000` facturados y `-$30.000` de pérdida |
| [`04-monitoreo-precios`](./04-monitoreo-precios) | Comparativa automatizada de precios contra API externa | `requests`, `try/except`, `timeout` | Excel con marca horaria y captura de errores sin cortar el script |
| [`05-pedidos-poo`](./05-pedidos-poo) | Motor de descuentos escalonados por recurrencia y volumen | POO, módulo nativo `csv` | Total neto `$575.500` encapsulado en `class Pedido` |
| [`06-validacion-datos-poo`](./06-validacion-datos-poo) | Validación automática de calidad de datos | POO, manejo de excepciones | Reglas de negocio y cuarentena de registros corruptos |

### Bloque 2 · Estadística Aplicada a Negocios
| Carpeta | Problema de negocio | Técnica / Librerías | Resultado clave |
| :--- | :--- | :--- | :--- |
| [`07-estadistica-outliers`](./07-estadistica-outliers) | La trampa del ticket promedio frente a compras mayoristas | Media vs. mediana, IQR (`pandas`) | Media engañosa `$61.400` vs. mediana real `$20.750` |
| [`08-estabilidad_proveedores`](./08-estabilidad_proveedores) | Evaluación de consistencia y variabilidad de proveedores | Estadística descriptiva (`pandas`) | Comparativa de dispersión para reducir demoras |
| [`09-correlacion_ventas`](./09-correlacion_ventas) | Métricas de vanidad vs. variables que mueven ventas | Correlación de Pearson (`.corr()`) | Pauta `+0.96` · Visitas `+0.89` · Likes `+0.03` |
| [`10-pareto_clientes`](./10-pareto_clientes) | Detección de cartera vital y riesgo de concentración | Percentiles, `.cumsum()` | 2 de 10 clientes (`20%`) sostienen `$800.000` (`80%`) |
| [`11-prueba_ab`](./11-prueba_ab) | Validar si una nueva landing vendió más o fue azar | Test *t* de Student (`scipy.stats`) | Versión A `$6.000` vs. B `$17.000` · `p-value = 0.0100` |

### Bloque 3 · Visualización de Datos y Storytelling
| Carpeta | Entregable visual | Técnica / Librerías | Archivo generado |
| :--- | :--- | :--- | :--- |
| [`11b-grafico_canales`](./11b-grafico_canales) | Barras horizontales ejecutivas con meta y color semántico | `matplotlib` | `reporte_canales.png` |
| [`12-tendencia_ventas`](./12-tendencia_ventas) | Tendencia real (media móvil 7 días) vs. ruido diario + anotación | `matplotlib`, `rolling(7)` | `tendencia_ventas.png` |
| [`13-pareto_visual`](./13-pareto_visual) | Diagrama de Pareto en doble eje (barras + curva acumulada) | `matplotlib`, `twinx()` | `pareto_reclamos.png` |
| [`14-heatmap_horarios`](./14-heatmap_horarios) | Mapa de calor de ventas por día y franja horaria | `seaborn`, `pivot_table` | `heatmap_ventas.png` |
| [`15-grafico_interactivo`](./15-grafico_interactivo) | Burbujas interactivas (precio, volumen, margen y categoría) | `plotly.express` | `mapa_productos.html` |

<p align="center">
  <img src="./13-pareto_visual/pareto_reclamos.png" width="48%" alt="Pareto de Reclamos" />
  <img src="./14-heatmap_horarios/heatmap_ventas.png" width="48%" alt="Heatmap de Ventas por Horario" />
</p>

### Bloque 4 · SQL para Ciencia de Datos (SQLite nativo)
| Carpeta | Problema de negocio | Cláusulas SQL aplicadas | Resultado clave |
| :--- | :--- | :--- | :--- |
| [`16-sql_clientes_inactivos`](./16-sql_clientes_inactivos) | Recuperación de clientes dormidos o sin primera compra | `LEFT JOIN`, `GROUP BY`, `HAVING`, `COALESCE` | Aísla compradores inactivos y cuentas sin compras |
| [`17-sql_segmentacion_clientes`](./17-sql_segmentacion_clientes) | Clasificación automática de cartera (Oro / Plata / Bronce) | `CASE WHEN`, `LEFT JOIN`, `COALESCE` | Segmenta según gasto acumulado sin exportar a Excel |
| [`18-sql_ranking_categorias`](./18-sql_ranking_categorias) | Podio de productos líderes dentro de cada rubro | `RANK() OVER (PARTITION BY ...)` | Rankings independientes por categoría sin perder filas |
| [`19-sql_ciclo_recompra`](./19-sql_ciclo_recompra) | Frecuencia promedio entre compras para reposición | CTE (`WITH`), `LAG()`, `julianday()` | Calcula cada cuántos días vuelve cada cliente |
| [`20-sql_auditoria_duplicados`](./20-sql_auditoria_duplicados) | Detección de cobros repetidos con distinto ID | CTE (`WITH`), `ROW_NUMBER()`, `CASE WHEN` | Separa `$607.000` bruto vs. `$302.000` limpio |

### Bloque 5 · Machine Learning Aplicado a Negocios
| Carpeta | Problema de negocio | Modelo / Algoritmo | Resultado clave |
| :--- | :--- | :--- | :--- |
| [`21-predecir_ventas_ml`](./21-predecir_ventas_ml) | Proyectar facturación según presupuesto de pauta | `LinearRegression` (`shuffle=False`) | Base `$80.000` · `$8,50` por `$1` · `MAE` `$3.000` |
| [`22-segmentacion_kmeans`](./22-segmentacion_kmeans) | Descubrir perfiles de compra sin umbrales manuales | `KMeans` + `StandardScaler` | 3 perfiles automáticos: VIP, Recurrente y Ocasional |
| [`23-alerta_churn_ml`](./23-alerta_churn_ml) | Alerta temprana de probabilidad de abandono (*churn*) | `LogisticRegression` (`predict_proba`) | Riesgo por cliente (Alto / Medio / Bajo) |
| [`24-priorizar_leads_ml`](./24-priorizar_leads_ml) | Reglas interpretables para priorizar consultas entrantes | `DecisionTreeClassifier` (`max_depth=2`) | Separa prospectos `ALTA (Cerrar)` vs. `BAJA (Nutrir)` |
| [`25-detectar_anomalias_ml`](./25-detectar_anomalias_ml) | Detección no supervisada de pagos fuera de patrón | `IsolationForest` | Aísla 2 alertas: `$480.000 (03:00 hs)` y `$290.000 (23:00 hs)` |

---

## 🛠️ Stack tecnológico y ejecución local

* **Lenguaje:** Python 3 (módulos nativos `csv`, `sqlite3`, `datetime`).
* **Análisis y ML:** `pandas`, `scipy`, `scikit-learn`, `openpyxl`, `requests`.
* **Visualización:** `matplotlib`, `seaborn`, `plotly`.

```bash
git clone https://github.com/DiegoDataSet/diegodataset-analytics-portfolio.git
cd diegodataset-analytics-portfolio
python3 -m venv .venv && source .venv/bin/activate
pip install pandas openpyxl requests scipy matplotlib seaborn plotly scikit-learn

# Ejemplo: ejecutar el pipeline integrador
cd pipeline-integrador-ventas
python pipeline_integrador.py
```

---

## 👤 Sobre mí y contacto

**Diego — DiegoDataSet** · Salta, Argentina (Remoto y por proyecto)  
Análisis de datos con Python & SQL · Desarrollo web · Marketing digital · Seguridad básica y Soporte IT (Windows, macOS y Linux).

**Formación y certificaciones:**
* **Universidad Nacional de Chilecito (UNDEC), La Rioja** — Estudios en curso (2027)
* **UPATECO, Salta** — Técnico Científico de Datos · Logística y Transporte
* **IBM Data Science** — Professional Certificate

**Contacto:**
* 🌐 **Web:** [diegodataset.dev](https://diegodataset.dev)
* 💼 **LinkedIn:** [Diego Angel Choque Diaz](https://www.linkedin.com/in/diego-angel-choque-diaz-239902395)