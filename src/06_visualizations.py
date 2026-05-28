import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_PATH = BASE_DIR / "data" / "clean" / "enadid_p3_clean.csv"
OR_PATH = BASE_DIR / "output" / "modelos" / "odds_ratios.csv"
OUTPUT_DIR = BASE_DIR / "output" / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "font.size": 11,
    "axes.titlesize": 14,
    "axes.labelsize": 12,
})

entidad_nombres = {
    1: "Aguascalientes", 2: "Baja California", 3: "Baja California Sur", 4: "Campeche",
    5: "Coahuila", 6: "Colima", 7: "Chiapas", 8: "Chihuahua", 9: "CDMX",
    10: "Durango", 11: "Guanajuato", 12: "Guerrero", 13: "Hidalgo", 14: "Jalisco",
    15: "México", 16: "Michoacán", 17: "Morelos", 18: "Nayarit", 19: "Nuevo León",
    20: "Oaxaca", 21: "Puebla", 22: "Querétaro", 23: "Quintana Roo", 24: "SLP",
    25: "Sinaloa", 26: "Sonora", 27: "Tabasco", 28: "Tamaulipas", 29: "Tlaxcala",
    30: "Veracruz", 31: "Yucatán", 32: "Zacatecas"
}

print("Cargando datos...")
df = pd.read_csv(CLEAN_PATH)
df["entidad_nombre"] = df["Id_Entidad"].map(entidad_nombres)

estrato_labels = {1: "Bajo", 2: "Medio bajo", 3: "Medio alto", 4: "Alto"}
tam_labels = {1: "<2,500", 2: "2,500-14,999", 3: "15,000-99,999", 4: "100,000+"}

# =============================================
# 6.1 — Tasa de asistencia por entidad (barras horizontales)
# =============================================
print("6.1 — Gráfico: asistencia por entidad...")
tasas_ent = df.groupby("entidad_nombre")["asiste"].mean().sort_values()

fig, ax = plt.subplots(figsize=(10, 12))
colors = plt.cm.RdYlGn(tasas_ent.values)
bars = ax.barh(tasas_ent.index, tasas_ent.values * 100, color=colors, edgecolor="none")
ax.axvline(df["asiste"].mean() * 100, color="gray", linestyle="--", alpha=0.7, label=f'Media nacional: {df["asiste"].mean()*100:.1f}%')
ax.set_xlabel("Tasa de asistencia escolar (%)")
ax.set_title("Tasa de asistencia escolar por entidad federativa\nJóvenes 18-24 años")
ax.legend()
for i, (_, v) in enumerate(tasas_ent.items()):
    ax.text(v * 100 + 0.3, i, f"{v*100:.1f}%", va="center", fontsize=9)
plt.tight_layout()
fig.savefig(OUTPUT_DIR / "fig01_asistencia_por_entidad.png", dpi=150)
plt.close()

# =============================================
# 6.2 — Barras: asistencia por estrato × localidad
# =============================================
print("6.2 — Gráfico: asistencia por estrato y localidad...")
ct = pd.crosstab([df["estrato_SD"], df["Tam_local"]], df["asiste"])
ct["tasa"] = ct[1] / (ct[0] + ct[1]) * 100
ct = ct.reset_index()
ct["estrato_label"] = ct["estrato_SD"].map(estrato_labels)
ct["tam_label"] = ct["Tam_local"].map(tam_labels)

fig, ax = plt.subplots(figsize=(10, 6))
sns.barplot(data=ct, x="estrato_label", y="tasa", hue="tam_label",
            palette="viridis", ax=ax, edgecolor="none")
ax.set_xlabel("Estrato sociodemográfico")
ax.set_ylabel("Tasa de asistencia (%)")
ax.set_title("Tasa de asistencia por estrato y tamaño de localidad")
ax.legend(title="Tamaño localidad", bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()
fig.savefig(OUTPUT_DIR / "fig02_asistencia_estrato_localidad.png", dpi=150, bbox_inches="tight")
plt.close()

# =============================================
# 6.3 — Odds Ratios con IC 95%
# =============================================
print("6.3 — Gráfico: Odds Ratios...")
or_df = pd.read_csv(OR_PATH)

# Keep only entidad rows (not ref, not estrato, not tam)
ent_rows = or_df[or_df["variable"].str.startswith("Id_Entidad_") & ~or_df["variable"].str.contains("ref")].copy()
ent_rows["ent_num"] = ent_rows["variable"].str.extract(r"(\d+)").astype(int)
ent_rows["nombre"] = ent_rows["ent_num"].map(entidad_nombres)
ent_rows = ent_rows.sort_values("odds_ratio")

fig, ax = plt.subplots(figsize=(10, 10))
ax.errorbar(ent_rows["odds_ratio"], ent_rows["nombre"],
            xerr=[ent_rows["odds_ratio"] - ent_rows["ci_95_inf"],
                  ent_rows["ci_95_sup"] - ent_rows["odds_ratio"]],
            fmt="o", color="steelblue", ecolor="gray", capsize=3, markersize=6)
ax.axvline(1.0, color="red", linestyle="--", alpha=0.5, label="OR = 1 (Aguascalientes)")
ax.set_xlabel("Odds Ratio (escala log)")
ax.set_ylabel("Entidad federativa")
ax.set_title("Odds Ratios de asistencia escolar por entidad\n(controlando por estrato y localidad)")
ax.set_xscale("log")
ax.legend()
plt.tight_layout()
fig.savefig(OUTPUT_DIR / "fig03_odds_ratios_entidad.png", dpi=150)
plt.close()

# =============================================
# 6.4 — Tasa de asistencia por estrato (simple)
# =============================================
print("6.4 — Gráfico: asistencia por estrato...")
fig, ax = plt.subplots(figsize=(8, 5))
tasas_estrato = df.groupby("estrato_SD")["asiste"].mean() * 100
bars = ax.bar([estrato_labels[i] for i in tasas_estrato.index], tasas_estrato.values,
              color=sns.color_palette("Blues_r", 4), edgecolor="none")
ax.set_ylabel("Tasa de asistencia (%)")
ax.set_title("Tasa de asistencia escolar por estrato sociodemográfico")
for bar, val in zip(bars, tasas_estrato.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5, f"{val:.1f}%",
            ha="center", fontsize=11, fontweight="bold")
plt.tight_layout()
fig.savefig(OUTPUT_DIR / "fig04_asistencia_por_estrato.png", dpi=150)
plt.close()

# =============================================
# 6.5 — Tasa de asistencia por localidad
# =============================================
print("6.5 — Gráfico: asistencia por localidad...")
fig, ax = plt.subplots(figsize=(8, 5))
tasas_tam = df.groupby("Tam_local")["asiste"].mean() * 100
bars = ax.bar([tam_labels[i] for i in tasas_tam.index], tasas_tam.values,
              color=sns.color_palette("Oranges_r", 4), edgecolor="none")
ax.set_ylabel("Tasa de asistencia (%)")
ax.set_title("Tasa de asistencia escolar por tamaño de localidad")
for bar, val in zip(bars, tasas_tam.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5, f"{val:.1f}%",
            ha="center", fontsize=11, fontweight="bold")
plt.tight_layout()
fig.savefig(OUTPUT_DIR / "fig05_asistencia_por_localidad.png", dpi=150)
plt.close()

print(f"\nFiguras exportadas a {OUTPUT_DIR}/")
print("=== HITO 6 (visualizaciones) COMPLETADO ===")
