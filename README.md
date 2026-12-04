# Clasificador tradicional de prendas para inspección visual de seguridad industrial

Proyecto del Corte 2 (Examen 2) – Visión por Computadora.

## Integrantes

- Yohan Alejandro Collahuazo
- Emmanuel Parra Ocampo
- Juan José Ocampo
- Juan Sebastián Atis Chávez
- Harrison Quitumbo Sánchez
- Yesid Alejandro Yela

## Objetivo

Construir y evaluar un clasificador tradicional (por ejemplo, SVM) que reconozca categorías de
prendas de protección a partir de recortes de imágenes de la base de datos pública SH17.

> **Limitación importante:** el sistema reconoce la *apariencia visual* de una prenda.
> No certifica que la prenda proteja ni que cumpla una norma de seguridad industrial.

## Estado del proyecto

| Etapa | Estado |
|---|---|
| 1. Selección de la base de datos | Hecha: SH17 (ver `docs/etapa1_base_de_datos.md`) |
| 2. Selección de categorías | Hecha: casco, chaleco, guantes, calzado y tapabocas (ver `docs/etapa2_categorias.md`) |
| 3. Preparación de datos | En curso |
| 4. Extracción de características | Pendiente |
| 5. Entrenamiento | Pendiente |
| 6. Evaluación | Pendiente |
| 7. Análisis de errores | Pendiente |
| 8. Guardado y reproducción | Pendiente |

## Estructura actual

```text
README.md                         ← este archivo
requirements.txt                  ← librerías necesarias
docs/etapa1_base_de_datos.md      ← por qué elegimos SH17, licencia y cita
docs/registro_trabajo.md          ← registro de actividades y del uso de LLMs
notebooks/01_exploracion_dataset.ipynb ← descarga y exploración de SH17 en Colab
src/descargar_datos.py            ← descarga SH17 a data/original/ (uso local)
results/exploracion/              ← tablas y figuras de la exploración (generadas en Colab)
```

La carpeta `models/` se creará cuando tengamos un modelo entrenado.

## Cómo ejecutar

### Opción A: Google Colab (para reproducir cada etapa)

| Notebook | Abrir |
|---|---|
| 01 – Exploración de SH17 | [Abrir en Colab](https://colab.research.google.com/github/harrysanchez2204-netizen/clasificador-prendas-de-seguridad/blob/main/notebooks/01_exploracion_dataset.ipynb) |

Ejecutar las celdas en orden (*Entorno de ejecución* → *Ejecutar todas*). Si Kaggle pide
autenticación, ver las instrucciones dentro del notebook.

### Opción B: computador local (Windows, Python 3.12 o superior)

Desde la carpeta del proyecto, en PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe src\descargar_datos.py
```

El último comando descarga SH17 en `data/original/` (esta carpeta no se sube a GitHub).

## Datos

Los datos **no** se suben al repositorio (son pesados). Se descargan con el notebook desde:
https://www.kaggle.com/datasets/mugheesahmad/sh17-dataset-for-ppe-detection
(licencia CC BY-NC-SA 4.0).
