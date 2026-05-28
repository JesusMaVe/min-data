# ENADID 2023 — Asociaciones con la asistencia escolar

Análisis de las asociaciones entre **estrato sociodemográfico**, **tamaño de localidad** y **entidad federativa** con la **asistencia escolar** de jóvenes de 18 a 24 años en México, usando microdatos de la ENADID 2023 (INEGI).

---

## Requisitos previos

| Herramienta | Versión mínima | Cómo verificar |
|------------|---------------|----------------|
| **Docker** | 24+ | `docker --version` |
| **Docker Compose** | 2.20+ | `docker compose version` |

### Instalación

- **macOS:** Descargar [Docker Desktop](https://www.docker.com/products/docker-desktop/) e instalarlo
- **Windows:** Descargar [Docker Desktop](https://www.docker.com/products/docker-desktop/) y habilitar WSL2
- **Linux:** `sudo apt install docker.io docker-compose-v2`

Una vez instalado, abre Docker Desktop (o inicia el servicio en Linux) y verifica con los comandos de arriba.

---

## Descargar los datos

Los microdatos de ENADID 2023 se descargan del sitio del INEGI:

1. Ir a https://www.inegi.org.mx/programas/enadid/2023/
2. Sección **Microdatos** → **Base de Personas** y **Base de Hogares**
3. Colocar los archivos CSV en la carpeta `BD_Proyecto/` del proyecto

El proyecto espera estos archivos:

```
BD_Proyecto/
├── BD Persona.csv        (~37 MB)
└── BD Hogares.csv        (~4.5 MB)
```

> **Nota:** La carpeta `BD_Proyecto/` está en `.gitignore`, no se sube al repositorio.

---

## Cómo ejecutar el proyecto

### 1. Pararse en la carpeta del proyecto

```bash
cd /ruta/del/proyecto/min-data
```

### 2. Construir la imagen de Docker

```bash
docker compose build app
```

Esto descarga Python 3.14 e instala las librerías necesarias (pandas, scikit-learn, matplotlib, seaborn, streamlit). Tarda ~2 minutos la primera vez.

### 3. Ejecutar los scripts en orden

Cada script depende del anterior, deben correrse secuencialmente:

```bash
# 1 — Cargar los CSVs originales a una base SQLite
docker compose run --rm app src/01_load_data.py

# 2 — Unir Personas + Hogares, filtrar jóvenes 18-24, limpiar datos
docker compose run --rm app src/02_clean_join.py

# 3 — Generar tablas cruzadas (asistencia × estrato, localidad, entidad)
docker compose run --rm app src/03_crosstabs.py

# 4 — Pruebas Chi-cuadrado y V de Cramer
docker compose run --rm app src/04_association_tests.py

# 5 — Regresión logística con Odds Ratios
docker compose run --rm app src/05_logistic_model.py

# 6 — Generar gráficas PNG
docker compose run --rm app src/06_visualizations.py
```

### 4. Abrir el dashboard interactivo

```bash
docker compose --profile dashboard up streamlit
```

Luego abre tu navegador en **http://localhost:8501**

Para detener el dashboard: `Ctrl + C` en la terminal donde se está ejecutando.

---

## Estructura del proyecto

```
min-data/
├── Dockerfile              ← Configuración del contenedor
├── docker-compose.yml      ← Define servicios (app + dashboard)
├── requirements.txt        ← Librerías de Python
├── .gitignore              ← Archivos ignorados por git
├── README.md               ← Este archivo
│
├── BD_Proyecto/            ← [TU DESCARGAS] CSVs originales del INEGI
│   ├── BD Persona.csv
│   └── BD Hogares.csv
│
├── DiccionarioEncuesta/    ← [TU DESCARGAS] Documentación de la encuesta
│   ├── Diccionario de Datos.xlsx
│   └── hogar_enadid23.pdf
│
├── data/
│   ├── raw/enadid.db       ← [GENERADO] Base SQLite
│   └── clean/enadid_p3_clean.csv  ← [GENERADO] Dataset procesado
│
├── src/                    ← Código del análisis
│   ├── 01_load_data.py
│   ├── 02_clean_join.py
│   ├── 03_crosstabs.py
│   ├── 04_association_tests.py
│   ├── 05_logistic_model.py
│   ├── 06_visualizations.py
│   └── app.py              ← Dashboard Streamlit
│
├── output/                 ← [GENERADO] Resultados
│   ├── tablas/             ← Tablas cruzadas y pruebas
│   ├── figures/            ← Gráficas PNG
│   └── modelos/            ← Coeficientes y métricas
│
├── reporte/
│   ├── reporte.md          ← Reporte técnico (fuente)
│   └── reporte.pdf         ← Reporte en PDF
│
├── contexto.md             ← Guía del proyecto (no se sube a git)
└── doc/                    ← Documentación de cada script
```

---

## Vista rápida de cada script

| Script | Qué hace | Input | Output |
|--------|----------|-------|--------|
| `01_load_data.py` | Lee CSVs y crea base SQLite | `BD_Proyecto/*.csv` | `data/raw/enadid.db` |
| `02_clean_join.py` | JOIN, filtra 18-24, recodifica | `enadid.db` | `data/clean/enadid_p3_clean.csv` |
| `03_crosstabs.py` | Tablas de contingencia | `enadid_p3_clean.csv` | `output/tablas/*.csv` |
| `04_association_tests.py` | Chi-cuadrado, V de Cramer | `enadid_p3_clean.csv` | `output/tablas/pruebas_asociacion.csv` |
| `05_logistic_model.py` | Regresión logística, Odds Ratios | `enadid_p3_clean.csv` | `output/modelos/*.csv,*.json` |
| `06_visualizations.py` | Gráficas PNG | datos + odds_ratios | `output/figures/*.png` |
| `app.py` | Dashboard Streamlit | varios de `output/` | `http://localhost:8501` |

---

## Resultados principales

| Indicador | Valor |
|-----------|-------|
| Tasa global de asistencia (18-24) | **33.9%** |
| Estrato Bajo | **15.4%** asiste |
| Estrato Alto | **60.7%** asiste |
| Localidad <2,500 hab | **43.4%** asiste |
| Localidad 100,000+ hab | **18.6%** asiste |
| Entidad con mayor asistencia | **CDMX** (51.5%) |
| Entidad con menor asistencia | **Chiapas** (20.6%) |
| χ² Estrato × Asistencia | **2,689** (p < 0.001, V = 0.260) |
| χ² Localidad × Asistencia | **1,745** (p < 0.001, V = 0.209) |
| χ² Entidad × Asistencia | **562** (p < 0.001, V = 0.119) |
| OR del estrato (por nivel) | **1.857** (IC 95%: 1.809–1.906) |
| AUC-ROC del modelo | **0.675** |

---

## Pregunta de investigación

> **Pregunta 3:** ¿Qué asociaciones existen entre el estrato sociodemográfico, el tamaño de localidad, la entidad federativa y la asistencia escolar en edad de educación superior?

**Enfoque:** análisis relacional, tablas cruzadas, pruebas de asociación y modelo estadístico.

---

## Solución de problemas comunes

| Problema | Solución |
|----------|----------|
| `docker: command not found` | Docker no está instalado. Ve a https://www.docker.com/products/docker-desktop/ |
| `docker compose: command not found` | Usa `docker-compose` (con guión) en versiones antiguas, o actualiza Docker |
| Puerto 8501 en uso | Cambia el puerto en `docker-compose.yml`: `"8502:8501"` |
| Los scripts fallan por memoria | Docker tiene 8GB RAM asignados por defecto. Aumenta en Docker Desktop → Settings → Resources |
| Error al importar pandas | Vuelve a construir: `docker compose build app --no-cache` |
| No aparecen datos en el dashboard | Asegúrate de haber corrido los scripts 01 a 05 primero |
