# 04_association_tests.py

Aplica pruebas estadísticas de asociación entre asistencia escolar y cada variable independiente.

## Input

| Archivo | Ruta |
|---------|------|
| Dataset limpio | `data/clean/enadid_p3_clean.csv` (generado por `02_clean_join.py`) |

## Output

| Archivo | Contenido |
|---------|-----------|
| `output/tablas/pruebas_asociacion.csv` | Resumen: χ², gl, p-valor, V de Cramer por variable |

## Técnicas aplicadas

### Chi-cuadrado (χ²)

Evalúa si la asociación entre dos variables categóricas es estadísticamente significativa.

- **H₀:** Las variables son independientes (no hay asociación)
- **H₁:** Las variables están asociadas
- Si p < 0.05, se rechaza H₀

### V de Cramer

Mide la fuerza de la asociación en una escala de 0 a 1:

| Valor | Fuerza |
|-------|--------|
| 0.0 - 0.1 | Débil |
| 0.1 - 0.3 | Moderada |
| 0.3 - 0.5 | Fuerte |
| 0.5+ | Muy fuerte |

### Residuos estandarizados

Identifica qué celdas de la tabla contribuyen más a la asociación. Valores |residual| > 2 indican celdas con más/menos casos de los esperados bajo independencia.

## Resultados esperados

```
            variable    chi2  gl  p_value  cramers_v  significativa    fuerza
Estrato sociodemográfico 2689   3      0.0      0.260          True  moderada
Tamaño de localidad      1745   3      0.0      0.209          True  moderada
Entidad federativa        562  31      0.0      0.119          True  moderada
```

## Dependencias

- Requiere `data/clean/enadid_p3_clean.csv` (Hito 2)
