# 06_visualizations.py

Genera 5 gráficos estáticos en PNG a partir de los datos limpios y los resultados del modelo.

## Input

| Archivo | Ruta |
|---------|------|
| Dataset limpio | `data/clean/enadid_p3_clean.csv` |
| Odds Ratios | `output/modelos/odds_ratios.csv` |

## Output (output/figures/)

| Archivo | Descripción |
|---------|-------------|
| `fig01_asistencia_por_entidad.png` | Barras horizontales: tasa de asistencia por entidad federativa (ordenado ascendente). Línea punteada = media nacional. Color degradado Rojo-Amarillo-Verde según la tasa. |
| `fig02_asistencia_estrato_localidad.png` | Barras agrupadas: tasa de asistencia por estrato SD, separado por tamaño de localidad (4 barras por estrato). Muestra la interacción entre ambas variables. |
| `fig03_odds_ratios_entidad.png` | Forest plot: Odds Ratios con IC 95% para cada entidad (vs Aguascalientes). Escala logarítmica en X. Línea roja = OR = 1 (sin efecto). |
| `fig04_asistencia_por_estrato.png` | Barras simples: tasa de asistencia por estrato SD con valor porcentual sobre cada barra. |
| `fig05_asistencia_por_localidad.png` | Barras simples: tasa de asistencia por tamaño de localidad con valor porcentual sobre cada barra. |

## Librerías

- `matplotlib` — gráficos base
- `seaborn` — paletas de colores (`viridis`, `RdYlGn`, `Blues_r`, `Oranges_r`)

## Notas

- Estas figuras **no se muestran automáticamente** en el dashboard de Streamlit ni en el reporte. Están pensadas para insertarse manualmente en documentos o presentaciones.
- Las figuras se guardan a 150 DPI en formato PNG.

## Dependencias

- Requiere `data/clean/enadid_p3_clean.csv` (Hito 2)
- Requiere `output/modelos/odds_ratios.csv` (Hito 5)
