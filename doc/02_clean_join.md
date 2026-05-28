# 02_clean_join.py

Integra las bases de Personas y Hogares, filtra la población de estudio (18-24 años) y recodifica la variable de asistencia escolar.

## Input

| Archivo | Ruta |
|---------|------|
| Base SQLite | `data/raw/enadid.db` (generada por `01_load_data.py`) |

## Output

| Archivo | Ruta |
|---------|------|
| Dataset limpio | `data/clean/enadid_p3_clean.csv` (2.2 MB, ~39,814 registros, 13 columnas) |

## Qué hace

1. **JOIN** — cruza `personas` con `hogares` por `Id_Vivienda` + `Id_Hogar` (LEFT JOIN desde personas)
2. **Filtro** — conserva solo registros con `edad` entre 18 y 24 años
3. **Recodifica asistencia** — `Asis_ac_escolar` (1=asiste, 2=no asiste) → `asiste` (1/0)
4. **Selecciona columnas** relevantes para el análisis:

| Columna | Descripción |
|---------|-------------|
| `Id_Vivienda` | Identificador de vivienda |
| `Id_Hogar` | Identificador de hogar |
| `Id_persona` | Identificador de persona |
| `edad` | Edad (18-24) |
| `sexo` | Sexo (1=hombre, 2=mujer) |
| `Asis_ac_escolar` | Asistencia escolar original (1, 2) |
| `asiste` | **Variable objetivo** (1=asiste, 0=no asiste) |
| `Id_Entidad` | Entidad federativa (1-32) |
| `Tam_local` | Tamaño de localidad (1-4) |
| `estrato_SD` | Estrato sociodemográfico (1-4) |
| `Tipo_Familia` | Tipo de familia |
| `Total_Per_Hog` | Total de personas en el hogar |
| `niv_esc_jefe` | Nivel de escolaridad del jefe del hogar |

5. **Elimina valores perdidos** en `asiste` (~12K registros sin dato de asistencia se descartan)
6. Exporta a CSV

## Dependencias

- Requiere `data/raw/enadid.db` (Hito 1)
