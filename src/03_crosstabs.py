import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_PATH = BASE_DIR / "data" / "clean" / "enadid_p3_clean.csv"
OUTPUT_DIR = BASE_DIR / "output" / "tablas"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("Cargando dataset limpio...")
df = pd.read_csv(CLEAN_PATH)
print(f"  Registros: {len(df):,}")

total = len(df)
tasa_global = df["asiste"].mean()
print(f"\n=== TASA DE ASISTENCIA GLOBAL ===")
print(f"  {tasa_global*100:.1f}% (asisten {df['asiste'].sum():,} de {total:,})")

# --- Labels ---
estrato_labels = {1: "Bajo", 2: "Medio bajo", 3: "Medio alto", 4: "Alto"}
tam_local_labels = {1: "Menos de 2,500 hab", 2: "2,500 - 14,999 hab", 3: "15,000 - 99,999 hab", 4: "100,000 o más hab"}

entidad_nombres = {
    1: "Aguascalientes", 2: "Baja California", 3: "Baja California Sur", 4: "Campeche",
    5: "Coahuila", 6: "Colima", 7: "Chiapas", 8: "Chihuahua", 9: "Ciudad de México",
    10: "Durango", 11: "Guanajuato", 12: "Guerrero", 13: "Hidalgo", 14: "Jalisco",
    15: "México", 16: "Michoacán", 17: "Morelos", 18: "Nayarit", 19: "Nuevo León",
    20: "Oaxaca", 21: "Puebla", 22: "Querétaro", 23: "Quintana Roo", 24: "San Luis Potosí",
    25: "Sinaloa", 26: "Sonora", 27: "Tabasco", 28: "Tamaulipas", 29: "Tlaxcala",
    30: "Veracruz", 31: "Yucatán", 32: "Zacatecas"
}

# --- Helper ---
def tasa_asistencia(series):
    return series.mean()

def cross_table(df, group_col, group_labels=None):
    """Returns a summary table with counts and rates per group."""
    grp = df.groupby(group_col)["asiste"]
    res = pd.DataFrame({
        "total": grp.count(),
        "asiste": grp.sum(),
        "no_asiste": grp.count() - grp.sum(),
        "tasa_asistencia_pct": grp.mean() * 100
    }).reset_index()
    if group_labels:
        res["categoria"] = res[group_col].map(group_labels)
    res = res.sort_values("tasa_asistencia_pct", ascending=False)
    return res

# =====================================================
print("\n" + "="*60)
print("  3.1 — TASA DE ASISTENCIA POR CADA VARIABLE")
print("="*60)

print("\n--- Por estrato sociodemográfico (1-4) ---")
t_estrato = cross_table(df, "estrato_SD", estrato_labels)
print(t_estrato.to_string(index=False))

print("\n--- Por tamaño de localidad (1-4) ---")
t_local = cross_table(df, "Tam_local", tam_local_labels)
print(t_local.to_string(index=False))

print("\n--- Por entidad federativa (1-32) ---")
t_entidad = cross_table(df, "Id_Entidad", entidad_nombres)
print(t_entidad.to_string(index=False))

# =====================================================
print("\n" + "="*60)
print("  3.2 — TABLA CRUZADA: asiste × estrato_SD")
print("="*60)
ct_estrato = pd.crosstab(df["estrato_SD"], df["asiste"],
                         margins=True, margins_name="Total")
ct_estrato.columns = ["No asiste", "Asiste", "Total"]
ct_estrato.index.name = "Estrato SD"
print(ct_estrato)

# =====================================================
print("\n" + "="*60)
print("  3.3 — TABLA CRUZADA: asiste × Tam_local")
print("="*60)
ct_local = pd.crosstab(df["Tam_local"], df["asiste"],
                       margins=True, margins_name="Total")
ct_local.columns = ["No asiste", "Asiste", "Total"]
ct_local.index.name = "Tamaño localidad"
print(ct_local)

# =====================================================
print("\n" + "="*60)
print("  3.4 — TABLA CRUZADA: asiste × Id_Entidad")
print("="*60)
ct_ent = pd.crosstab(df["Id_Entidad"], df["asiste"],
                     margins=True, margins_name="Total")
ct_ent.columns = ["No asiste", "Asiste", "Total"]
ct_ent.index.name = "Entidad"
print(ct_ent)

# =====================================================
print("\n" + "="*60)
print("  3.5 — TABLA DE 3 VÍAS: asiste × estrato × localidad")
print("="*60)
ct_3v = pd.crosstab([df["estrato_SD"], df["Tam_local"]], df["asiste"])
ct_3v.columns = ["No asiste", "Asiste"]
ct_3v.index.names = ["Estrato SD", "Tam local"]
print(ct_3v)

# =====================================================
# Exportar todo
print("\n" + "="*60)
print("  EXPORTANDO RESULTADOS")
print("="*60)

summary = pd.concat([
    t_estrato.assign(variable="estrato_SD"),
    t_local.assign(variable="Tam_local"),
    t_entidad.assign(variable="Id_Entidad"),
])

summary.to_csv(OUTPUT_DIR / "tablas_cruzadas.csv", index=False)
ct_estrato.to_csv(OUTPUT_DIR / "ct_estrato.csv")
ct_local.to_csv(OUTPUT_DIR / "ct_local.csv")
ct_ent.to_csv(OUTPUT_DIR / "ct_entidad.csv")
ct_3v.to_csv(OUTPUT_DIR / "ct_3v_estrato_localidad.csv")

print(f"  Exportados a {OUTPUT_DIR}/")
print("\n=== HITO 3 COMPLETADO ===")
