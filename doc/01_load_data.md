# 01_load_data.py

Carga los CSVs originales de ENADID 2023 a una base SQLite para consultas eficientes.

## Input

| Archivo | Ruta | Formato |
|---------|------|---------|
| Base Personas | `BD_Proyecto/BD Persona.csv` | CSV (359,018 registros, 44 columnas) |
| Base Hogares | `BD_Proyecto/BD Hogares.csv` | CSV (108,894 registros, 12 columnas) |

## Output

| Archivo | Ruta |
|---------|------|
| Base SQLite | `data/raw/enadid.db` (~55 MB) |

## Qué hace

1. Lee ambos CSVs con pandas (tipifica `Id_Vivienda`, `Id_Hogar`, `Id_persona` como string para evitar pérdida de precisión)
2. Crea la base SQLite `data/raw/enadid.db`
3. Carga cada CSV como tabla (`personas`, `hogares`)
4. Crea índices por `Id_Vivienda` + `Id_Hogar` (para el JOIN posterior) y por `edad` (para el filtro)
5. Verifica conteos de registros

## Dependencias

- Ningún script anterior necesario
- Requiere los CSVs en `BD_Proyecto/`
