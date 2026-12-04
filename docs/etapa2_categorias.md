# Etapa 2 – Selección de categorías

**Decisión del equipo (2026-12-03):** el clasificador reconocerá 5 categorías.

| Categoría (nombre en el proyecto) | Clase en SH17 | Recortes ≥ 64 px | Fotos distintas* |
|---|---|---|---|
| casco | `helmet` | 749 | 466 |
| chaleco | `safety-vest` | 441 | 213 |
| guantes | `gloves` | 2.467 | 1.321 |
| calzado | `shoes` | 3.763 | 1.570 |
| tapabocas | `face-mask` | 591 | 395 |

\* "Fotos distintas" cuenta todas las cajas de la clase, sin filtrar por tamaño.
Fuente: `results/exploracion/objetos_por_clase.csv` y `results/exploracion/tamano_recortes_por_clase.csv`,
generados con el notebook 01 en Colab.

## Criterios usados

1. Que sea una prenda o elemento de protección (no una parte del cuerpo ni una herramienta).
2. Que tenga suficientes recortes y en muchas fotos distintas (la prueba se hace por foto).
3. Que los recortes tengan buen tamaño (usamos solo los de lado menor ≥ 64 píxeles).
4. Que no se confunda con otra categoría de una forma que ni una persona sabría resolver.

## Clases descartadas y por qué

| Clase | Motivo |
|---|---|
| person, hands, head, face, ear, foot | Son partes del cuerpo, no prendas |
| tool | Es una herramienta, no una prenda |
| glasses | En los ejemplos revisados casi todas son gafas comunes, no de protección |
| medical-suit, safety-suit | Muy pocos ejemplos (157 y 240) y se parecen entre sí (overoles blancos en ambas) |
| ear-mufs, face-guard | Muy pocos ejemplos (318 y 134) |

## Limitaciones que debemos reportar

- **"calzado" no significa calzado de seguridad.** SH17 etiqueta como `shoes` cualquier zapato,
  incluso sandalias. El modelo reconoce *que hay un zapato*, no si es una bota de seguridad.
- **Desbalance:** hay unas 8 veces más recortes de calzado que de chaleco. Se tratará en la Etapa 3.
- **Chaleco con pocas fotos:** con 213 fotos, la parte de prueba tendrá alrededor de 40 fotos de
  chaleco. Su resultado será menos confiable que el de las demás categorías.
