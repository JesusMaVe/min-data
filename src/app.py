import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_PATH = BASE_DIR / "data" / "clean" / "enadid_p3_clean.csv"
TABLAS_DIR = BASE_DIR / "output" / "tablas"
OR_PATH = BASE_DIR / "output" / "modelos" / "odds_ratios.csv"
FIGS_DIR = BASE_DIR / "output" / "figures"

st.set_page_config(page_title="ENADID 2023 — Pregunta 3", layout="wide")

st.title("ENADID 2023 — Asociaciones con la asistencia escolar")
st.markdown("**Pregunta 3:** ¿Qué asociaciones existen entre el estrato sociodemográfico, "
            "el tamaño de localidad, la entidad federativa y la asistencia escolar "
            "en jóvenes de 18 a 24 años en México?")

df = pd.read_csv(CLEAN_PATH)

entidad_nombres = {
    1: "Aguascalientes", 2: "Baja California", 3: "Baja California Sur", 4: "Campeche",
    5: "Coahuila", 6: "Colima", 7: "Chiapas", 8: "Chihuahua", 9: "CDMX",
    10: "Durango", 11: "Guanajuato", 12: "Guerrero", 13: "Hidalgo", 14: "Jalisco",
    15: "México", 16: "Michoacán", 17: "Morelos", 18: "Nayarit", 19: "Nuevo León",
    20: "Oaxaca", 21: "Puebla", 22: "Querétaro", 23: "Quintana Roo", 24: "SLP",
    25: "Sinaloa", 26: "Sonora", 27: "Tabasco", 28: "Tamaulipas", 29: "Tlaxcala",
    30: "Veracruz", 31: "Yucatán", 32: "Zacatecas"
}
df["entidad"] = df["Id_Entidad"].map(entidad_nombres)
estrato_labels = {1: "Bajo", 2: "Medio bajo", 3: "Medio alto", 4: "Alto"}
tam_labels_cat = {1: "<2,500 hab", 2: "2,500-14,999 hab", 3: "15,000-99,999 hab", 4: "100,000+ hab"}
df["estrato_label"] = df["estrato_SD"].map(estrato_labels)
df["tam_label"] = df["Tam_local"].map(tam_labels_cat)

tab1, tab2, tab3 = st.tabs(["📊 Descriptivo", "🔗 Asociaciones", "📈 Modelo"])

# =============================================
# TAB 1 — Descriptivo
# =============================================
with tab1:
    st.header("Análisis descriptivo")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total jóvenes 18-24", f"{len(df):,}")
    with col2:
        tasa = df["asiste"].mean()
        st.metric("Tasa de asistencia", f"{tasa*100:.1f}%",
                  delta=f"{df['asiste'].sum():,} asisten")
    with col3:
        st.metric("No asisten", f"{(1-df['asiste']).sum():,}",
                  delta=f"{(1-tasa)*100:.1f}%", delta_color="inverse")

    st.subheader("Tasa de asistencia por variable")

    col_a, col_b = st.columns(2)
    with col_a:
        fig, ax = plt.subplots(figsize=(6, 4))
        tasas_e = df.groupby("estrato_label", sort=False)["asiste"].mean() * 100
        order = ["Bajo", "Medio bajo", "Medio alto", "Alto"]
        tasas_e = tasas_e.reindex(order)
        bars = ax.bar(tasas_e.index, tasas_e.values, color=sns.color_palette("Blues_r", 4))
        ax.set_ylabel("%")
        ax.set_title("Por estrato sociodemográfico")
        for bar, v in zip(bars, tasas_e.values):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height()+0.5, f"{v:.1f}%",
                    ha="center", fontweight="bold")
        st.pyplot(fig)

    with col_b:
        fig, ax = plt.subplots(figsize=(6, 4))
        order_t = ["<2,500 hab", "2,500-14,999 hab", "15,000-99,999 hab", "100,000+ hab"]
        tasas_t = df.groupby("tam_label", sort=False)["asiste"].mean() * 100
        tasas_t = tasas_t.reindex(order_t)
        bars = ax.bar(tasas_t.index, tasas_t.values, color=sns.color_palette("Oranges_r", 4))
        ax.set_ylabel("%")
        ax.set_title("Por tamaño de localidad")
        for bar, v in zip(bars, tasas_t.values):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height()+0.5, f"{v:.1f}%",
                    ha="center", fontweight="bold")
        st.pyplot(fig)

    st.subheader("Tasa de asistencia por entidad federativa")
    fig, ax = plt.subplots(figsize=(10, 10))
    tasas_ent = df.groupby("entidad")["asiste"].mean().sort_values() * 100
    colors = plt.cm.RdYlGn(tasas_ent.values / 100)
    ax.barh(tasas_ent.index, tasas_ent.values, color=colors)
    ax.axvline(df["asiste"].mean() * 100, color="gray", linestyle="--", alpha=0.7,
               label=f'Media: {df["asiste"].mean()*100:.1f}%')
    ax.set_xlabel("Tasa de asistencia (%)")
    ax.legend()
    st.pyplot(fig)

# =============================================
# TAB 2 — Asociaciones
# =============================================
with tab2:
    st.header("Pruebas de asociación")

    pruebas = pd.read_csv(TABLAS_DIR / "pruebas_asociacion.csv")

    col1, col2, col3 = st.columns(3)
    for i, (_, row) in enumerate(pruebas.iterrows()):
        cols = [col1, col2, col3]
        with cols[i]:
            st.metric(
                row["variable"],
                f"χ² = {row['chi2']:,.0f}",
                delta=f"V = {row['cramers_v']:.3f} ({row['fuerza']})"
            )

    st.subheader("Tablas cruzadas")
    sel_var = st.selectbox("Selecciona variable", ["estrato_SD", "Tam_local", "Id_Entidad"])
    ct = pd.crosstab(df[sel_var], df["asiste"])
    ct.columns = ["No asiste", "Asiste"]
    ct["Total"] = ct.sum(axis=1)
    ct["Tasa (%)"] = (ct["Asiste"] / ct["Total"] * 100).round(1)
    st.dataframe(ct, use_container_width=True)

    st.subheader("Intersección: estrato × localidad (tasa de asistencia %)")
    pivot = df.pivot_table(values="asiste", index="estrato_label", columns="tam_label",
                           aggfunc="mean") * 100
    pivot = pivot.round(1)
    st.dataframe(pivot.style.background_gradient(cmap="RdYlGn"), use_container_width=True)

# =============================================
# TAB 3 — Modelo
# =============================================
with tab3:
    st.header("Regresión Logística")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("AUC-ROC", "0.675")
    with col2:
        st.metric("Accuracy", "68.2%")
    with col3:
        st.metric("Precision", "58.1%")
    with col4:
        st.metric("Recall", "21.9%")

    st.subheader("Odds Ratios por entidad (vs Aguascalientes)")
    or_df = pd.read_csv(OR_PATH)
    ent_rows = or_df[or_df["variable"].str.startswith("Id_Entidad_") & ~or_df["variable"].str.contains("ref")].copy()
    ent_rows["ent_num"] = ent_rows["variable"].str.extract(r"(\d+)").astype(int)
    ent_rows["nombre"] = ent_rows["ent_num"].map(entidad_nombres)
    ent_rows = ent_rows.sort_values("odds_ratio")

    fig, ax = plt.subplots(figsize=(10, 10))
    ax.errorbar(ent_rows["odds_ratio"], ent_rows["nombre"],
                xerr=[ent_rows["odds_ratio"] - ent_rows["ci_95_inf"],
                      ent_rows["ci_95_sup"] - ent_rows["odds_ratio"]],
                fmt="o", color="steelblue", ecolor="gray", capsize=3, markersize=6)
    ax.axvline(1.0, color="red", linestyle="--", alpha=0.5, label="OR = 1 (Ags)")
    ax.set_xlabel("Odds Ratio (escala log)")
    ax.set_xscale("log")
    ax.legend()
    st.pyplot(fig)

    st.subheader("Interpretación")
    st.markdown("""
    - **Estrato SD**: OR = **1.857** por nivel — por cada estrato que se asciende, la odds de asistir
      aumenta **85.7%** (IC 95%: 1.81–1.91).
    - **Localidad (vs <2,500 hab)**: vivir en localidades más urbanizadas **reduce** la odds de asistir.
      Localidad 100,000+ hab tiene OR = 0.577 (42% menos odds).
    - **Entidad**: Campeche (OR = 2.40), Tabasco (OR = 2.22), Hidalgo (OR = 2.19) y CDMX (OR = 2.04)
      tienen las mayores odds de asistencia respecto a Aguascalientes.
    """)

st.markdown("---")
st.markdown("**Fuente:** ENADID 2023 — INEGI | Jóvenes de 18 a 24 años")
