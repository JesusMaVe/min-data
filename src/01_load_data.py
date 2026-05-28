import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "BD_Proyecto"
DB_PATH = BASE_DIR / "data" / "raw" / "enadid.db"
CLEAN_DIR = BASE_DIR / "data" / "clean"

DB_PATH.parent.mkdir(parents=True, exist_ok=True)
CLEAN_DIR.mkdir(parents=True, exist_ok=True)

print("Leyendo BD Persona.csv...")
personas = pd.read_csv(RAW_DIR / "BD Persona.csv", dtype={"Id_Vivienda": str, "Id_Hogar": str, "Id_persona": str})
print(f"  Registros: {len(personas):,}")
print(f"  Columnas: {list(personas.columns)}")

print("\nLeyendo BD Hogares.csv...")
hogares = pd.read_csv(RAW_DIR / "BD Hogares.csv", dtype={"Id_Vivienda": str, "Id_Hogar": str})
print(f"  Registros: {len(hogares):,}")
print(f"  Columnas: {list(hogares.columns)}")

print("\nCreando base SQLite...")
conn = sqlite3.connect(str(DB_PATH))

personas.to_sql("personas", conn, if_exists="replace", index=False)
hogares.to_sql("hogares", conn, if_exists="replace", index=False)

print("Creando índices...")
conn.execute("CREATE INDEX IF NOT EXISTS idx_personas_viv_hog ON personas(Id_Vivienda, Id_Hogar)")
conn.execute("CREATE INDEX IF NOT EXISTS idx_hogares_viv_hog ON hogares(Id_Vivienda, Id_Hogar)")
conn.execute("CREATE INDEX IF NOT EXISTS idx_personas_edad ON personas(edad)")

conn.commit()

# sanity checks
for table in ("personas", "hogares"):
    count = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"  {table}: {count:,} registros")

conn.close()
print(f"\nBase guardada en: {DB_PATH}")
print(f"Tamaño: {DB_PATH.stat().st_size / 1e6:.1f} MB")
