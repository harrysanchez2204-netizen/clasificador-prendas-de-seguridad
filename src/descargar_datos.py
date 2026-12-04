"""Descarga la base de datos SH17 desde Kaggle a la carpeta data/original/.

Uso (desde la carpeta raíz del proyecto):
    python src/descargar_datos.py

Si se ejecuta otra vez, no vuelve a descargar: reutiliza la copia que ya existe.
"""
import os
from pathlib import Path

CARPETA_PROYECTO = Path(__file__).resolve().parent.parent
CARPETA_DATOS_ORIGINALES = CARPETA_PROYECTO / 'data' / 'original'
NOMBRE_DATASET_KAGGLE = 'mugheesahmad/sh17-dataset-for-ppe-detection'


def descargar_sh17():
    """Descarga SH17 (si hace falta) y devuelve la ruta donde quedaron los archivos."""
    # kagglehub guarda las descargas en la carpeta indicada por esta variable
    os.environ['KAGGLEHUB_CACHE'] = str(CARPETA_DATOS_ORIGINALES)
    import kagglehub  # se importa después de fijar la carpeta de destino
    return Path(kagglehub.dataset_download(NOMBRE_DATASET_KAGGLE))


if __name__ == '__main__':
    ruta = descargar_sh17()
    print('SH17 disponible en:', ruta)
