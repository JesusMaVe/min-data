# Asociaciones entre estrato sociodemográfico, tamaño de localidad, entidad federativa y asistencia escolar en educación superior

**Minería de datos para analizar brechas de inclusión en educación superior con ENADID 2023**

| Campo | Detalle |
|-------|---------|
| **Asignatura** | Minería de datos |
| **Fuente de datos** | ENADID 2023 — Base de Personas y Base de Hogares |
| **Población** | Jóvenes de 18 a 24 años en México |
| **Herramientas** | Python 3.14, Docker, scikit-learn, Streamlit |

---

## Resumen ejecutivo

Este proyecto analiza las asociaciones entre el estrato sociodemográfico, el tamaño de localidad y la entidad federativa con la asistencia escolar de jóvenes de 18 a 24 años en México, utilizando los microdatos de la ENADID 2023. Se integraron las bases de Personas y Hogares obteniendo 39,814 registros. Mediante tablas cruzadas, pruebas Chi-cuadrado, V de Cramer y regresión logística se encontró que las tres variables presentan asociaciones estadísticamente significativas (p < 0.001) con la asistencia escolar. El estrato sociodemográfico muestra la asociación más fuerte (V = 0.260), seguido del tamaño de localidad (V = 0.209) y la entidad federativa (V = 0.119). El modelo de regresión logística reveló que por cada nivel adicional de estrato, la odds de asistir aumenta 85.7% (OR = 1.857, IC 95%: 1.809–1.906), mientras que residir en localidades de 100,000+ habitantes reduce la odds en 42.3% respecto a localidades menores a 2,500 habitantes.

---

## 1. Introducción

La educación superior constituye un nivel estratégico para la movilidad social, el desarrollo profesional y la reducción de desigualdades. Sin embargo, el acceso y la continuidad escolar no se distribuyen de manera homogénea entre los distintos grupos sociales. La Encuesta Nacional de la Dinámica Demográfica (ENADID) 2023 ofrece información sociodemográfica relevante para estudiar la asistencia escolar y el nivel educativo alcanzado.

Este proyecto se enfoca en analizar las asociaciones entre tres factores estructurales —estrato sociodemográfico, tamaño de localidad y entidad federativa— y la asistencia escolar de jóvenes en edad de cursar educación superior (18 a 24 años).

---

## 2. Planteamiento del problema

La inclusión en educación superior constituye un desafío relevante para el sistema educativo mexicano. Factores como el estrato sociodemográfico, el tamaño de localidad y la entidad federativa pueden incidir en las oportunidades reales de acceso y permanencia en el sistema educativo. La ENADID 2023 proporciona una base de datos amplia y representativa que permite analizar estas desigualdades desde una perspectiva sociodemográfica.

**Pregunta de investigación:** ¿Qué asociaciones existen entre el estrato sociodemográfico, el tamaño de localidad, la entidad federativa y la asistencia escolar en edad de educación superior?

---

## 3. Objetivos

**Objetivo general:** Analizar las asociaciones entre estrato sociodemográfico, tamaño de localidad y entidad federativa con la asistencia escolar de jóvenes de 18 a 24 años en México mediante la ENADID 2023.

**Objetivos específicos:**
1. Construir una base analítica integrada a partir de Personas y Hogares.
2. Describir los patrones de asistencia escolar por estrato, localidad y entidad.
3. Identificar brechas de asistencia mediante tablas cruzadas.
4. Evaluar la significancia estadística y fuerza de las asociaciones.
5. Cuantificar el efecto de cada variable mediante un modelo de regresión logística.
6. Comunicar los resultados mediante un dashboard interactivo.

---

## 4. Descripción de los datos

| Base | Registros | Columnas | Fuente |
|------|-----------|----------|--------|
| Personas | 359,018 | 44 | ENADID 2023 |
| Hogares | 108,894 | 12 | ENADID 2023 |
| Integrada (18-24) | 39,814 | 13 | JOIN + filtro |

**Variables seleccionadas:**

| Variable | Tipo | Descripción |
|----------|------|-------------|
| `asiste` | Binaria (0/1) | Asiste a la escuela (recodificada de `Asis_ac_escolar`) |
| `estrato_SD` | Ordinal (1-4) | Estrato sociodemográfico: 1=Bajo, 2=Medio bajo, 3=Medio alto, 4=Alto |
| `Tam_local` | Ordinal (1-4) | Tamaño de localidad: 1=<2,500 hab, 2=2,500-14,999, 3=15,000-99,999, 4=100,000+ |
| `Id_Entidad` | Nominal (1-32) | Entidad federativa |
| `edad` | Discreta (18-24) | Edad en años cumplidos |

---

## 5. Metodología

### 5.1 Infraestructura

Se utilizó Python 3.14 dentro de un contenedor Docker para garantizar reproducibilidad. Los datos se almacenaron en SQLite para consultas eficientes con limitación de memoria RAM (8 GB).

### 5.2 Procesamiento

1. **Integración:** JOIN de Personas y Hogares mediante `Id_Vivienda` e `Id_Hogar`.
2. **Filtro:** Población de 18 a 24 años (39,814 registros).
3. **Recodificación:** `Asis_ac_escolar` → `asiste` (1 = asiste, 0 = no asiste).
4. **Valores perdidos:** Se verificaron códigos 97/98/99; ninguna de las 5 variables clave presentó valores perdidos.

### 5.3 Técnicas analíticas

- **Análisis descriptivo:** Tasas de asistencia por grupo.
- **Tablas cruzadas:** Contingencia entre asistencia y cada variable.
- **Prueba Chi-cuadrado ($\chi^2$):** Para evaluar significancia estadística de las asociaciones.
- **V de Cramer:** Para cuantificar la fuerza de la asociación (0 = nula, 1 = perfecta).
- **Regresión logística:** Para estimar Odds Ratios con intervalos de confianza del 95%, controlando por las demás variables.

---

## 6. Resultados descriptivos

### 6.1 Tasa global de asistencia

De los 39,814 jóvenes de 18 a 24 años, **13,483 asisten** a la escuela (33.9%) y **26,331 no asisten** (66.1%).

### 6.2 Asistencia por estrato sociodemográfico

| Estrato | Total | Asiste | Tasa |
|---------|-------|--------|------|
| Bajo (1) | 7,126 | 1,098 | **15.4%** |
| Medio bajo (2) | 21,566 | 6,796 | **31.5%** |
| Medio alto (3) | 7,907 | 3,639 | **46.0%** |
| Alto (4) | 3,215 | 1,950 | **60.7%** |

Existe un gradiente claro: la tasa de asistencia aumenta progresivamente con el estrato, desde 15.4% en el estrato más bajo hasta 60.7% en el más alto —una brecha de 45.3 puntos porcentuales.

### 6.3 Asistencia por tamaño de localidad

| Tamaño localidad | Total | Asiste | Tasa |
|------------------|-------|--------|------|
| <2,500 hab | 18,182 | 7,897 | **43.4%** |
| 2,500–14,999 hab | 6,506 | 2,166 | **33.3%** |
| 15,000–99,999 hab | 6,489 | 1,814 | **28.0%** |
| 100,000+ hab | 8,637 | 1,606 | **18.6%** |

A diferencia de lo esperado, la asistencia es **mayor en localidades rurales** (43.4%) y disminuye conforme aumenta el tamaño de localidad, alcanzando solo 18.6% en localidades de 100,000 o más habitantes.

### 6.4 Asistencia por entidad federativa

Las cinco entidades con mayor tasa de asistencia son:
1. **CDMX** — 51.5%
2. **México** — 42.7%
3. **Campeche** — 41.1%
4. **Sinaloa** — 39.4%
5. **Chihuahua** — 38.9%

Las cinco con menor tasa:
1. **Chiapas** — 20.6%
2. **Michoacán** — 24.1%
3. **Guerrero** — 24.9%
4. **Guanajuato** — 26.3%
5. **Oaxaca** — 26.8%

La brecha entre la entidad con mayor (CDMX, 51.5%) y menor (Chiapas, 20.6%) tasa es de 30.9 puntos porcentuales.

---

## 7. Resultados de minería de datos

### 7.1 Pruebas de asociación

| Variable | χ² | gl | p-valor | V de Cramer | Fuerza |
|----------|------|------|---------|-------------|--------|
| Estrato SD | 2,689.07 | 3 | < 0.001 | 0.260 | Moderada |
| Tamaño localidad | 1,744.63 | 3 | < 0.001 | 0.209 | Moderada |
| Entidad federativa | 561.52 | 31 | < 0.001 | 0.119 | Moderada |

Las tres asociaciones son estadísticamente significativas (p < 0.001). El estrato sociodemográfico presenta la asociación más fuerte, seguido del tamaño de localidad y, con menor intensidad, la entidad federativa.

### 7.2 Regresión logística

**Métricas del modelo:**
- Accuracy: 68.2%
- AUC-ROC: 0.675
- Precisión: 58.1%
- Recall: 21.9%

**Estrato sociodemográfico:** OR = **1.857** por cada nivel adicional (IC 95%: 1.809–1.906). Esto significa que por cada estrato que se asciende (ej. de Bajo a Medio bajo), la odds de asistir a la escuela se multiplica por 1.86. Comparando el estrato Alto contra el Bajo, la odds es 1.857³ ≈ 6.4 veces mayor.

**Tamaño de localidad (ref: <2,500 hab):**

| Categoría | OR | IC 95% | Interpretación |
|-----------|-----|--------|----------------|
| 2,500–14,999 hab | 0.825 | 0.774–0.880 | 17.5% menos odds |
| 15,000–99,999 hab | 0.726 | 0.678–0.778 | 27.4% menos odds |
| 100,000+ hab | 0.577 | 0.537–0.619 | **42.3% menos odds** |

Controlar por estrato y entidad no elimina el patrón inverso: a mayor urbanidad, menor probabilidad de asistencia escolar.

**Entidad federativa (ref: Aguascalientes):** Las entidades con mayor odds de asistencia son Campeche (OR = 2.40), Tabasco (OR = 2.22), Hidalgo (OR = 2.19), CDMX (OR = 2.04) y Yucatán (OR = 2.01). Las que no difieren significativamente de Aguascalientes son Baja California (OR = 0.99), Guanajuato (OR = 1.02), Nuevo León (OR = 0.90), Michoacán (OR = 1.06), Jalisco (OR = 1.09) y Zacatecas (OR = 1.09).

---

## 8. Visualización y publicación

Los resultados se presentan en un **dashboard interactivo** desarrollado con Streamlit, accesible en `http://localhost:8501` con tres pestañas:

1. **Descriptivo:** Tasas de asistencia global y por variable con gráficas interactivas.
2. **Asociaciones:** Pruebas estadísticas, tablas cruzadas y matriz de intersección estrato-localidad.
3. **Modelo:** Odds Ratios, métricas e interpretación del modelo de regresión logística.

Adicionalmente, se generaron 5 figuras estáticas en formato PNG para su inclusión en reportes y presentaciones.

---

## 9. Discusión

Los resultados confirman que el estrato sociodemográfico, el tamaño de localidad y la entidad federativa están significativamente asociados con la asistencia escolar de jóvenes de 18 a 24 años. El hallazgo más notable es la relación inversa entre urbanidad y asistencia: las localidades rurales presentan mayor tasa de asistencia que las urbanas, incluso controlando por estrato y entidad.

Este patrón puede explicarse por varios factores: (1) en localidades rurales, los jóvenes que continúan estudiando después de la secundaria suelen migrar a cabeceras municipales o ciudades, por lo que quienes permanecen en la localidad de origen y asisten representan un grupo seleccionado; (2) en zonas urbanas, particularmente en grandes ciudades, hay más oportunidades de empleo que compiten con la asistencia escolar; (3) las localidades de mayor tamaño concentran población en condiciones de mayor vulnerabilidad.

El estrato sociodemográfico mostró la asociación más fuerte y consistente: a mejor estrato, mayor probabilidad de asistencia. Esto refleja las desigualdades estructurales en el acceso a la educación superior en México.

**Limitaciones:** La ENADID 2023 no permite analizar causas directas de abandono, reprobación o calidad educativa. Los resultados deben interpretarse como asociaciones, no como relaciones causales. Además, el modelo de regresión logística tiene un AUC-ROC de 0.675, indicando que las tres variables explican solo una parte de la variabilidad en la asistencia escolar.

---

## 10. Conclusiones

1. **El estrato sociodemográfico** es el factor con mayor asociación a la asistencia escolar: existe una brecha de 45.3 pp entre el estrato más bajo y el más alto.

2. **El tamaño de localidad** muestra una asociación inversa: las localidades rurales tienen 2.3 veces más tasa de asistencia que las grandes urbes (43.4% vs 18.6%).

3. **La entidad federativa** presenta diferencias significativas: CDMX duplica la tasa de Chiapas (51.5% vs 20.6%), y entidades como Campeche, Tabasco e Hidalgo muestran Odds Ratios superiores a 2.0.

4. **El modelo de regresión logística** confirma que, controlando por las demás variables, el estrato (OR = 1.86 por nivel) y la entidad federativa son predictores significativos de la asistencia escolar.

5. **La infraestructura en Docker** garantiza la reproducibilidad completa del análisis, y el dashboard en Streamlit facilita la exploración interactiva de los resultados.

---

## Referencias

- INEGI. (2024). *Encuesta Nacional de la Dinámica Demográfica (ENADID) 2023. Base de datos*. https://www.inegi.org.mx/programas/enadid/2023/
- INEGI. (2024). *Diccionario de datos de la ENADID 2023*. Documento técnico.
- Field, A. (2018). *Discovering Statistics Using IBM SPSS Statistics* (5th ed.). SAGE Publications.
- Hosmer, D. W., Lemeshow, S., & Sturdivant, R. X. (2013). *Applied Logistic Regression* (3rd ed.). Wiley.

---

## Anexos

### A. Estructura del proyecto

```
min-data/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
├── src/
│   ├── 01_load_data.py
│   ├── 02_clean_join.py
│   ├── 03_crosstabs.py
│   ├── 04_association_tests.py
│   ├── 05_logistic_model.py
│   ├── 06_visualizations.py
│   └── app.py
├── data/
│   ├── raw/enadid.db
│   └── clean/enadid_p3_clean.csv
├── output/
│   ├── tablas/
│   ├── figures/
│   └── modelos/
├── BD_Proyecto/
├── DiccionarioEncuesta/
├── contexto.md
└── hitos.md
```

### B. Cómo reproducir el análisis

```bash
# Construir y ejecutar todo el pipeline
docker compose run --rm app src/01_load_data.py
docker compose run --rm app src/02_clean_join.py
docker compose run --rm app src/03_crosstabs.py
docker compose run --rm app src/04_association_tests.py
docker compose run --rm app src/05_logistic_model.py
docker compose run --rm app src/06_visualizations.py

# Dashboard
docker compose --profile dashboard up streamlit
# Abrir http://localhost:8501
```
