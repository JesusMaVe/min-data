import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "raw" / "enadid.db"
OUTPUT_PATH = BASE_DIR / "data" / "clean" / "enadid_p3_clean.csv"

conn = sqlite3.connect(str(DB_PATH))

query = """
SELECT
    p.Id_Vivienda,
    p.Id_Hogar,
    p.Id_persona,
    p.edad,
    p.sexo,
    p.Asis_ac_escolar,
    h.Id_Entidad,
    h.Tam_local,
    h.estrato_SD,
    h.Tipo_Familia,
    h.Total_Per_Hog,
    h.niv_esc_jefe
FROM personas p
JOIN hogares h ON p.Id_Vivienda = h.Id_Vivienda AND p.Id_Hogar = h.Id_Hogar
"""

print("Ejecutando JOIN...")
df = pd.read_sql(query, conn)
print(f"  Registros totales: {len(df):,}")

print("\nFiltrando edad 18-24...")
df = df[(df["edad"] >= 18) & (df["edad"] <= 24)]
print(f"  Jóvenes 18-24: {len(df):,}")

print("\nRecodificando Asis_ac_escolar...")
print(f"  Valores únicos antes: {df['Asis_ac_escolar'].dropna().unique()}")
df["asiste"] = df["Asis_ac_escolar"].map({1.0: 1, 2.0: 0})
no_asis = df["asiste"].isna().sum()
if no_asis:
    print(f"  ⚠ {no_asis} registros sin dato de asistencia (se excluyen)")
    df = df.dropna(subset=["asiste"])
df["asiste"] = df["asiste"].astype(int)

print(f"\nDistribución asistencia:")
print(f"  Asiste: {df['asiste'].sum():,} ({df['asiste'].mean()*100:.1f}%)")
print(f"  No asiste: {(1-df['asiste']).sum():,} ({(1-df['asiste']).mean()*100:.1f}%)")

print("\nCodificación de variables:")
for col in ["estrato_SD", "Tam_local", "Id_Entidad", "sexo"]:
    print(f"  {col}: {df[col].dropna().unique().tolist()}")

print("\nValores faltantes por columna:")
missing = df.isna().sum()
missing = missing[missing > 0]
if len(missing):
    for col, v in missing.items():
        print(f"  {col}: {v} ({v/len(df)*100:.1f}%)")
else:
    print("  Ninguno")

print(f"\nExportando a {OUTPUT_PATH}...")
df.to_csv(OUTPUT_PATH, index=False)
print(f"  Registros: {len(df):,}")
print(f"  Columnas: {list(df.columns)}")
print(f"  Tamaño: {OUTPUT_PATH.stat().st_size / 1e6:.1f} MB")

conn.close()
