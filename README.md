# ENADID 2023 — Asociaciones con la asistencia escolar

Análisis de las asociaciones entre estrato sociodemográfico, tamaño de localidad y entidad federativa con la asistencia escolar de jóvenes de 18 a 24 años en México.

## Requisitos

- Docker
- Docker Compose

## Reproducir el análisis

```bash
# 1. Cargar datos a SQLite
docker compose run --rm app src/01_load_data.py

# 2. JOIN y limpieza (filtro 18-24)
docker compose run --rm app src/02_clean_join.py

# 3. Tablas cruzadas
docker compose run --rm app src/03_crosstabs.py

# 4. Pruebas de asociación
docker compose run --rm app src/04_association_tests.py

# 5. Regresión logística
docker compose run --rm app src/05_logistic_model.py

# 6. Visualizaciones
docker compose run --rm app src/06_visualizations.py

# 7. Dashboard interactivo
docker compose --profile dashboard up streamlit
# Abrir http://localhost:8501
```

## Estructura

```
src/             → Scripts de análisis (numerados 01-06)
data/raw/        → Base SQLite
data/clean/      → Dataset procesado
output/tablas/   → Tablas cruzadas y pruebas
output/figures/  → Gráficas PNG
output/modelos/  → Coeficientes y métricas
reporte/         → Reporte final
```

## Resultados principales

- **33.9%** de los jóvenes 18-24 asiste a la escuela
- **Estrato**: 15.4% (Bajo) → 60.7% (Alto) — brecha de 45.3 pp
- **Localidad**: 43.4% (<2,500 hab) → 18.6% (100,000+ hab) — relación inversa
- **Entidad**: 51.5% (CDMX) → 20.6% (Chiapas) — brecha de 30.9 pp
- Las tres asociaciones son significativas (p < 0.001)
- OR del estrato = 1.857 por nivel (IC 95%: 1.809–1.906)
