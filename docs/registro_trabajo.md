# Registro de trabajo del equipo

Aquí anotamos **qué hizo cada quien, cuándo y con qué evidencia** (commit, archivo, captura).
No se registra ninguna actividad sin que el integrante la confirme.

## 1. Actividades

| Fecha | Integrante | Actividad | Archivos / evidencia |
|---|---|---|---|
| 2026-12-03 | (por confirmar: quién dirigió la sesión) | Selección de SH17, estructura inicial del proyecto, notebook de exploración (con apoyo de Claude) | `docs/etapa1_base_de_datos.md`, `notebooks/01_exploracion_dataset.ipynb` |

## 2. Propuesta de reparto del trabajo (por confirmar por el equipo)

La idea es que cada persona sea "responsable" de una parte, pero que todos entiendan el proceso completo.

| Integrante | Responsabilidad principal propuesta |
|---|---|
| Yohan Alejandro Collahuazo | Base de datos y exploración (Etapas 1–2) |
| Emmanuel Parra Ocampo | Preparación de datos: recortes y partición por foto (Etapa 3) |
| Juan José Ocampo | Extracción de características: color, HOG, textura (Etapa 4) |
| Juan Sebastián Atis Chávez | Entrenamiento del SVM y ajuste de parámetros (Etapa 5) |
| Harrison Quitumbo Sánchez | Evaluación, métricas y análisis de errores (Etapas 6–7) |
| Yesid Alejandro Yela | Guardado del modelo, predicción, README, informe y video (Etapa 8) |

## 3. Uso de LLMs

| Fecha | Herramienta | Para qué | Propuesta recibida | Cómo la verificamos | Cambios que hicimos |
|---|---|---|---|---|---|
| 2026-12-03 | Claude (Claude Code) | Revisar la información de SH17 y proponer la estructura del proyecto | Usar SH17 recortando las cajas de cada prenda; partir entrenamiento/prueba por foto original | Se leyó el README y el `sh17.yaml` del repositorio oficial. **Pendiente:** confirmar la estructura real al ejecutar el notebook 01 | — |
