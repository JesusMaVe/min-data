import pandas as pd
import numpy as np
from scipy.stats import chi2_contingency
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_PATH = BASE_DIR / "data" / "clean" / "enadid_p3_clean.csv"
OUTPUT_DIR = BASE_DIR / "output" / "tablas"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("Cargando dataset...")
df = pd.read_csv(CLEAN_PATH)
print(f"  {len(df):,} registros\n")

entidad_nombres = {
    1: "Aguascalientes", 2: "Baja California", 3: "Baja California Sur", 4: "Campeche",
    5: "Coahuila", 6: "Colima", 7: "Chiapas", 8: "Chihuahua", 9: "Ciudad de México",
    10: "Durango", 11: "Guanajuato", 12: "Guerrero", 13: "Hidalgo", 14: "Jalisco",
    15: "México", 16: "Michoacán", 17: "Morelos", 18: "Nayarit", 19: "Nuevo León",
    20: "Oaxaca", 21: "Puebla", 22: "Querétaro", 23: "Quintana Roo", 24: "San Luis Potosí",
    25: "Sinaloa", 26: "Sonora", 27: "Tabasco", 28: "Tamaulipas", 29: "Tlaxcala",
    30: "Veracruz", 31: "Yucatán", 32: "Zacatecas"
}

estrato_labels = {1: "Bajo", 2: "Medio bajo", 3: "Medio alto", 4: "Alto"}
tam_local_labels = {1: "<2,500 hab", 2: "2,500-14,999 hab", 3: "15,000-99,999 hab", 4: "100,000+ hab"}


def cramers_v(contingency_table):
    """Calculate Cramer's V from a contingency table."""
    chi2 = chi2_contingency(contingency_table)[0]
    n = contingency_table.sum().sum()
    phi2 = chi2 / n
    k = min(contingency_table.shape) - 1
    return np.sqrt(phi2 / k)


def run_test(df, group_col, label, group_labels=None):
    print(f"\n{'='*60}")
    print(f"  PRUEBA: asiste × {label}")
    print(f"{'='*60}")

    ct = pd.crosstab(df[group_col], df["asiste"])
    ct.columns = ["No asiste", "Asiste"]

    chi2, p, dof, expected = chi2_contingency(ct)
    cv = cramers_v(ct)

    # Residuals: (observed - expected) / sqrt(expected)
    observed = ct.values
    std_residuals = (observed - expected) / np.sqrt(expected)

    print(f"  χ² = {chi2:.2f}")
    print(f"  gl  = {dof}")
    print(f"  p   = {p:.2e}")
    print(f"  V   = {cv:.4f}")

    interpretation = "significativa (p < 0.001)" if p < 0.001 else \
                     f"significativa (p = {p:.4f})" if p < 0.05 else \
                     "NO significativa (p ≥ 0.05)"
    strength = "fuerte" if cv >= 0.3 else "moderada" if cv >= 0.1 else "débil" if cv > 0 else "nula"
    print(f"\n  → Asociación {interpretation}")
    print(f"  → Fuerza: {strength} (V = {cv:.4f})")

    print(f"\n  — Residuos estandarizados (celdas que más contribuyen) —")
    cat_labels = [group_labels.get(i, str(i)) for i in ct.index] if group_labels else list(ct.index)
    col_labels = ["No asiste", "Asiste"]
    for i, cat in enumerate(cat_labels):
        for j, col in enumerate(col_labels):
            if abs(std_residuals[i, j]) > 2:
                direction = "más de lo esperado" if observed[i, j] > expected[i, j] else "menos de lo esperado"
                print(f"    {cat} × {col}: residual={std_residuals[i, j]:+.2f} ({direction})")

    return {
        "variable": label,
        "chi2": round(chi2, 2),
        "gl": dof,
        "p_value": p,
        "cramers_v": round(cv, 4),
        "significativa": p < 0.05,
        "fuerza": strength
    }


results = []

results.append(run_test(df, "estrato_SD", "Estrato sociodemográfico", estrato_labels))
results.append(run_test(df, "Tam_local", "Tamaño de localidad", tam_local_labels))
results.append(run_test(df, "Id_Entidad", "Entidad federativa", entidad_nombres))

print("\n" + "="*60)
print("  RESUMEN DE PRUEBAS DE ASOCIACIÓN")
print("="*60)
summary = pd.DataFrame(results)
summary = summary[["variable", "chi2", "gl", "p_value", "cramers_v", "significativa", "fuerza"]]
print(summary.to_string(index=False))

summary.to_csv(OUTPUT_DIR / "pruebas_asociacion.csv", index=False)
print(f"\nResultados exportados a {OUTPUT_DIR/'pruebas_asociacion.csv'}")
print("\n=== HITO 4 COMPLETADO ===")
