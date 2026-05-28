import pandas as pd
import numpy as np
import json
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_PATH = BASE_DIR / "data" / "clean" / "enadid_p3_clean.csv"
OUTPUT_DIR = BASE_DIR / "output" / "modelos"
FIGS_DIR = BASE_DIR / "output" / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
FIGS_DIR.mkdir(parents=True, exist_ok=True)

entidad_nombres = {
    1: "Aguascalientes", 2: "Baja California", 3: "Baja California Sur", 4: "Campeche",
    5: "Coahuila", 6: "Colima", 7: "Chiapas", 8: "Chihuahua", 9: "CDMX",
    10: "Durango", 11: "Guanajuato", 12: "Guerrero", 13: "Hidalgo", 14: "Jalisco",
    15: "México", 16: "Michoacán", 17: "Morelos", 18: "Nayarit", 19: "Nuevo León",
    20: "Oaxaca", 21: "Puebla", 22: "Querétaro", 23: "Quintana Roo", 24: "SLP",
    25: "Sinaloa", 26: "Sonora", 27: "Tabasco", 28: "Tamaulipas", 29: "Tlaxcala",
    30: "Veracruz", 31: "Yucatán", 32: "Zacatecas"
}

print("Cargando dataset...")
df = pd.read_csv(CLEAN_PATH)
y = df["asiste"]
print(f"Muestra: {len(df):,} (asisten {y.sum():,} | no {int((1-y).sum()):,})")

print("\n--- Preparando variables (One-Hot Encoding) ---")
X = pd.get_dummies(df[["estrato_SD", "Tam_local", "Id_Entidad"]],
                   columns=["Id_Entidad", "Tam_local"], drop_first=True, dtype=int)
feature_names = X.columns.tolist()
print(f"Features: {len(feature_names)} (estrato_SD + 3 Tam + 31 Entidad)")

print("\n--- Entrenando Regresión Logística ---")
model = LogisticRegression(C=1e9, solver="lbfgs", max_iter=1000)
model.fit(X, y)

y_pred = model.predict(X)
y_proba = model.predict_proba(X)[:, 1]

coef = model.coef_[0]
intercept = model.intercept_[0]
odds = np.exp(coef)

print("\n--- Odds Ratios ---")
or_df = pd.DataFrame({
    "variable": feature_names,
    "coeficiente": coef,
    "odds_ratio": odds
})

# Build reference rows
refs = [
    {"variable": "estrato_SD (por unidad)", "coeficiente": coef[0], "odds_ratio": odds[0]},
]
# Tam_local ref
tam_vars = [v for v in feature_names if v.startswith("Tam_local_")]
tam_ref_row = pd.DataFrame([{"variable": "Tam_local_1 (<2,500 hab) [ref]", "coeficiente": 0.0, "odds_ratio": 1.0}])
tam_rows = or_df[or_df["variable"].isin(tam_vars)].copy()
ent_vars = [v for v in feature_names if v.startswith("Id_Entidad_")]
ent_ref_row = pd.DataFrame([{"variable": "Id_Entidad_1 (Ags) [ref]", "coeficiente": 0.0, "odds_ratio": 1.0}])
ent_rows = or_df[or_df["variable"].isin(ent_vars)].copy()

# Proper CIs via Fisher information matrix
print("\n--- IC 95% via matriz de información ---")
pi = y_proba
W = np.diag(pi * (1 - pi))
XtWX = X.T @ W @ X
try:
    cov = np.linalg.inv(XtWX)
    se = np.sqrt(np.diag(cov))
    z = 1.96
    ci_lo = np.exp(coef - z * se)
    ci_hi = np.exp(coef + z * se)
except np.linalg.LinAlgError:
    print("  ⚠ No se pudo invertir la matriz; usando aprox. estándar")
    se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)))
    ci_lo = np.exp(coef - z * se)
    ci_hi = np.exp(coef + z * se)

estrato_row = pd.DataFrame([{
    "variable": "estrato_SD (por unidad)",
    "coeficiente": coef[0], "odds_ratio": odds[0],
    "ci_95_inf": ci_lo[0], "ci_95_sup": ci_hi[0]
}])

tam_df = tam_rows.copy()
tam_df["ci_95_inf"] = ci_lo[[feature_names.index(v) for v in tam_vars]]
tam_df["ci_95_sup"] = ci_hi[[feature_names.index(v) for v in tam_vars]]
tam_df = pd.concat([tam_ref_row, tam_df], ignore_index=True)

ent_df = ent_rows.copy()
ent_idxs = [feature_names.index(v) for v in ent_vars]
ent_df["ci_95_inf"] = ci_lo[ent_idxs]
ent_df["ci_95_sup"] = ci_hi[ent_idxs]
ent_df = pd.concat([ent_ref_row, ent_df], ignore_index=True)

# Print nicely
print("\n" + "="*60)
print("  ESTRATO SOCIODEMOGRÁFICO")
print("="*60)
for _, r in estrato_row.iterrows():
    print(f"  OR = {r['odds_ratio']:.3f}  (IC 95%: {r['ci_95_inf']:.3f} – {r['ci_95_sup']:.3f})  — por cada nivel adicional, la odds de asistir se multiplica por {r['odds_ratio']:.2f}")

print("\n" + "="*60)
print("  TAMAÑO DE LOCALIDAD (ref: <2,500 hab)")
print("="*60)
for _, r in tam_df.iterrows():
    label = r["variable"].replace("Tam_local_", "Localidad ")
    if "[ref]" in label:
        print(f"  {label:<40} OR = 1.000 (ref)")
    else:
        print(f"  {label:<40} OR = {r['odds_ratio']:.3f}  (IC 95%: {r['ci_95_inf']:.3f} – {r['ci_95_sup']:.3f})")

print("\n" + "="*60)
print("  ENTIDAD FEDERATIVA (ref: Aguascalientes)")
print("="*60)
for _, r in ent_df.iterrows():
    var = r["variable"]
    if "[ref]" in var:
        print(f"  {var:<43} OR = 1.000 (ref)")
    else:
        ent_num = int(var.split("_")[-1])
        name = entidad_nombres.get(ent_num, var)
        print(f"  {name:<30} OR = {r['odds_ratio']:.3f}  (IC 95%: {r['ci_95_inf']:.3f} – {r['ci_95_sup']:.3f})")

# --- Metrics ---
print("\n" + "="*60)
print("  MÉTRICAS DEL MODELO")
print("="*60)
cm = confusion_matrix(y, y_pred)
tn, fp, fn, tp = cm.ravel()
acc = (tp + tn) / len(y)
prec = tp / (tp + fp) if (tp + fp) > 0 else 0
rec = tp / (tp + fn) if (tp + fn) > 0 else 0
auc = roc_auc_score(y, y_proba)

print(f"  Accuracy:  {acc:.4f}")
print(f"  Precision: {prec:.4f}")
print(f"  Recall:    {rec:.4f}")
print(f"  AUC-ROC:   {auc:.4f}")
print(f"\n  Matriz de confusión:")
print(f"                Pred No   Pred Sí")
print(f"  Real No       {tn:>6}   {fp:>6}")
print(f"  Real Sí       {fn:>6}   {tp:>6}")

# --- ROC data ---
fpr, tpr, thresholds = roc_curve(y, y_proba)
min_len = min(len(fpr), len(tpr), len(thresholds))
pd.DataFrame({"fpr": fpr[:min_len], "tpr": tpr[:min_len], "threshold": thresholds[:min_len]}).to_csv(
    OUTPUT_DIR / "roc_curve.csv", index=False)

# --- Export ---
all_results = pd.concat([estrato_row, tam_df, ent_df], ignore_index=True)
all_results.to_csv(OUTPUT_DIR / "odds_ratios.csv", index=False)
metrics = {"accuracy": round(acc, 4), "precision": round(prec, 4), "recall": round(rec, 4),
           "auc_roc": round(auc, 4), "intercept": round(intercept, 4),
           "n": len(df), "n_asiste": int(y.sum()), "n_no_asiste": int((1-y).sum())}
with open(OUTPUT_DIR / "metricas_modelo.json", "w") as f:
    json.dump(metrics, f, indent=2)

print(f"\nResultados exportados a {OUTPUT_DIR}/")
print("=== HITO 5 COMPLETADO ===")
