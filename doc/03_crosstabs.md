# 03_crosstabs.py

Genera tablas de contingencia (cruzadas) entre la asistencia escolar y cada variable independiente.

## Input

| Archivo | Ruta |
|---------|------|
| Dataset limpio | `data/clean/enadid_p3_clean.csv` (generado por `02_clean_join.py`) |

## Output

| Archivo | Contenido |
|---------|-----------|
| `output/tablas/tablas_cruzadas.csv` | Resumen de tasas por grupo |
| `output/tablas/ct_estrato.csv` | Tabla: asiste × estrato_SD |
| `output/tablas/ct_local.csv` | Tabla: asiste × Tam_local |
| `output/tablas/ct_entidad.csv` | Tabla: asiste × Id_Entidad |
| `output/tablas/ct_3v_estrato_localidad.csv` | Tabla de 3 vías: asiste × estrato × localidad |

## Qué hace

1. Calcula **tasa global de asistencia** (33.9%)
2. Calcula **tasas por grupo** para cada variable:
   - Estrato SD (1-4, con etiquetas: Bajo, Medio bajo, Medio alto, Alto)
   - Tamaño localidad (1-4, con etiquetas descriptivas)
   - Entidad federativa (1-32, con nombres de estados)
3. Genera **tablas de contingencia** (frecuencias observadas) para cada cruce
4. Genera **tabla de 3 vías**: asistencia × estrato × localidad
5. Exporta todo a CSV

## Salida en consola

```
=== TASA DE ASISTENCIA GLOBAL ===
  33.9% (asisten 13,483 de 39,814)

--- Por estrato sociodemográfico ---
 estrato_SD  total  asiste  tasa_asistencia_pct
          4   3215    1950            60.65  Alto
          3   7907    3639            46.02  Medio alto
          2  21566    6796            31.51  Medio bajo
          1   7126    1098            15.41  Bajo
```

## Dependencias

- Requiere `data/clean/enadid_p3_clean.csv` (Hito 2)
