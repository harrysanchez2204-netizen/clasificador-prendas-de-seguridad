# Etapa 1 – Selección de la base de datos

## Base de datos elegida: SH17

| Dato | Valor (verificado en la fuente oficial) |
|---|---|
| Nombre | SH17 – Dataset for Human Safety and PPE Detection |
| Repositorio oficial | https://github.com/ahmadmughees/SH17dataset |
| Descarga (imágenes + etiquetas) | https://www.kaggle.com/datasets/mugheesahmad/sh17-dataset-for-ppe-detection |
| Cantidad de imágenes | 8.099 imágenes anotadas |
| Objetos anotados | 75.994 (en promedio 9,38 por imagen) |
| Número de clases | 17 |
| Origen de las imágenes | Fotografías reales tomadas del sitio Pexels |
| Resolución | Mínima 1920×1002, máxima 8192×5462 píxeles |
| Licencia | CC BY-NC-SA 4.0 (uso no comercial, citando a los autores, compartiendo igual) |
| Uso permitido según los autores | Educativo, investigación y análisis |

> Fuente de estos datos: README del repositorio oficial (consultado el 2026-12-03).
> La cantidad de objetos **por clase** no aparece en texto en el README (solo en una gráfica).
> Por eso la vamos a **medir nosotros** con el notebook `notebooks/01_exploracion_dataset.ipynb`.

### Las 17 clases (orden oficial del archivo `sh17.yaml`)

El número es el que aparece en los archivos de etiquetas:

| id | clase | id | clase | id | clase |
|---|---|---|---|---|---|
| 0 | person | 6 | foot | 12 | head |
| 1 | ear | 7 | tool | 13 | medical-suit |
| 2 | ear-mufs | 8 | glasses | 14 | shoes |
| 3 | face | 9 | gloves | 15 | safety-suit |
| 4 | face-guard | 10 | helmet | 16 | safety-vest |
| 5 | face-mask | 11 | hands | | |

**Cuidado:** el README muestra las clases en otro orden (numeradas del 1 al 17). El orden correcto
para leer las etiquetas es el del `sh17.yaml`, que es el que se muestra arriba.

## ¿Por qué esta base de datos?

1. **Es del tema exacto del proyecto.** Tiene cascos, chalecos, guantes, trajes de seguridad, etc.,
   fotografiados en ambientes de manufactura. Otras bases de prendas conocidas, como Fashion-MNIST
   (imágenes de ropa de 28×28 píxeles en escala de grises), son de ropa de moda, no de seguridad industrial.
2. **Son fotos reales**, con distintas luces, fondos y posturas. Eso hace que el problema sea más
   realista (y más difícil) que con fotos de catálogo.
3. **Sirve también para el Examen 3.** Las mismas imágenes tienen anotada a la persona (`person`),
   así que más adelante podremos detectar personas y pasarle sus prendas a nuestro clasificador.
4. **Es pública y tiene licencia clara** para uso académico.

## Algo importante: SH17 es de *detección*, no de *clasificación*

Una base de datos de **detección** no trae una imagen por prenda. Trae fotos completas con varias
personas, y un archivo de texto que dice *dónde* está cada objeto mediante un rectángulo
(llamado *bounding box* o caja delimitadora).

Ejemplo de una línea de etiqueta (formato YOLO):

```
10 0.512 0.230 0.080 0.095
```

Se lee así: "hay un objeto de la clase 10 (helmet), su centro está al 51,2 % del ancho y al 23 %
del alto de la foto, y la caja mide 8 % del ancho y 9,5 % del alto". Los valores van de 0 a 1
para que no dependan del tamaño de la foto.

**Lo que haremos:** recortar cada caja para obtener una imagen pequeña de la prenda (por ejemplo,
solo el casco). Esas son las "imágenes previamente delimitadas" que pide el Examen 2.

### Consecuencia para la partición entrenamiento/prueba

De una misma foto salen varios recortes (el casco y el chaleco de la misma persona, o los cascos de
varias personas de la misma escena). Si unos van a entrenamiento y otros a prueba, el modelo "ya
conoce" esa escena y el resultado sale engañosamente alto.

**Regla:** la partición se hará **por foto original**. Todos los recortes de una misma foto quedan
juntos, en entrenamiento o en prueba, nunca repartidos.

## Riesgos detectados (a revisar en la exploración)

- **Objetos muy pequeños:** según el README, 39.764 anotaciones ocupan menos del 1 % de la foto.
  Un recorte de pocos píxeles (por ejemplo, unas gafas lejanas) casi no tiene información útil.
  Habrá que fijar un **tamaño mínimo de recorte**.
- **Clases desbalanceadas:** es probable que haya muchas más manos que trajes médicos. Lo mediremos.
- **Formato de la descarga de Kaggle:** no pudimos leer su estructura de carpetas desde la web;
  el notebook de exploración la detecta automáticamente.

## Cita de la base de datos (para el informe)

H. M. Ahmad and A. Rahimi, "SH17: A dataset for human safety and personal protective equipment
detection in manufacturing industry," *Journal of Safety Science and Resilience*, 2024.
DOI: [10.1016/j.jnlssr.2024.09.002](https://doi.org/10.1016/j.jnlssr.2024.09.002).
Preprint: [arXiv:2407.04590](https://arxiv.org/abs/2407.04590).
