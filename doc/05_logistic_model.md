# 05_logistic_model.py

Entrena un modelo de regresión logística para estimar el efecto de cada variable sobre la asistencia escolar, controlando por las demás.

## Input

| Archivo | Ruta |
|---------|------|
| Dataset limpio | `data/clean/enadid_p3_clean.csv` (generado por `02_clean_join.py`) |

## Output

| Archivo | Contenido |
|---------|-----------|
| `output/modelos/odds_ratios.csv` | Odds Ratios con IC 95% por categoría |
| `output/modelos/metricas_modelo.json` | Accuracy, precisión, recall, AUC-ROC |
| `output/modelos/roc_curve.csv` | Datos de la curva ROC (FPR, TPR) |

## Especificación del modelo

- **Ecuación:** `log(p/(1-p)) = β₀ + β₁·estrato_SD + β₂·Tam_local_2 + β₃·Tam_local_3 + β₄·Tam_local_4 + β₅..₃₅·Id_Entidad_2..32`
- **Categorías de referencia:**
  - Tam_local: 1 (<2,500 hab)
  - Id_Entidad: 1 (Aguascalientes)
- **Variables:** 35 features (1 estrato + 3 Tam + 31 entidad)
- **Muestra:** 39,814 observaciones
- **Algoritmo:** `LogisticRegression(C=1e9, solver='lbfgs', max_iter=1000)` — sin regularización

## Salida (consola)

```
ESTRATO SOCIODEMOGRÁFICO
  OR = 1.857 (IC 95%: 1.809–1.906) — por cada nivel adicional

TAMAÑO DE LOCALIDAD (ref: <2,500 hab)
  Localidad 2           OR = 0.825 (0.774–0.880)
  Localidad 3           OR = 0.726 (0.678–0.778)
  Localidad 4           OR = 0.577 (0.537–0.619)

ENTIDAD FEDERATIVA (ref: Aguascalientes)
  Campeche  OR = 2.400 (2.082–2.768)
  CDMX      OR = 2.042 (1.776–2.348)
  Chiapas   OR = 1.244 (1.062–1.456)
  ...

MÉTRICAS
  Accuracy: 0.6821 | AUC-ROC: 0.6753
```

## Interpretación de Odds Ratio

- **OR > 1:** Mayor probabilidad de asistir respecto a la categoría de referencia
- **OR < 1:** Menor probabilidad de asistir
- **OR = 1:** Sin diferencia significativa
- Si el IC 95% no cruza 1, el efecto es significativo (p < 0.05)

## Dependencias

- Requiere `data/clean/enadid_p3_clean.csv` (Hito 2)
