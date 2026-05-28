# app.py — Dashboard Streamlit

Dashboard interactivo para explorar los resultados del análisis.

## Cómo ejecutar

```bash
docker compose --profile dashboard up streamlit
# Abrir http://localhost:8501
```

## Pestañas

### 📊 Descriptivo

- Métricas principales: total de jóvenes, tasa de asistencia, no asisten
- Gráfica de barras: asistencia por estrato SD
- Gráfica de barras: asistencia por tamaño de localidad
- Gráfica de barras horizontales: asistencia por entidad federativa (con media nacional)

### 🔗 Asociaciones

- Métricas de las 3 pruebas de asociación (χ² y V de Cramer)
- Tabla cruzada interactiva: seleccionar variable (estrato, localidad o entidad)
- Tabla pivote: intersección estrato × localidad con formato condicional (gradiente verde-rojo)

### 📈 Modelo

- Métricas del modelo: AUC-ROC (0.675), Accuracy (68.2%), Precision (58.1%), Recall (21.9%)
- Forest plot: Odds Ratios con IC 95% por entidad
- Interpretación textual de los resultados

## Input

| Archivo | Ruta |
|---------|------|
| Dataset limpio | `data/clean/enadid_p3_clean.csv` |
| Pruebas asociación | `output/tablas/pruebas_asociacion.csv` |
| Odds Ratios | `output/modelos/odds_ratios.csv` |

## Dependencias

- Requiere Hitos 1-5 completados
- No requiere Hito 6 (genera sus propias gráficas, no usa los PNG)
