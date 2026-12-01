# Actividad 2 (Opción B) — Parcial III: Dos modelos en una app

Aplicación en `app.py` que combina `google/mobilenet_v2_1.0_224` para clasificar imágenes y `Helsinki-NLP/opus-mt-en-es` (cargado con `AutoTokenizer` y `AutoModelForSeq2SeqLM` usando `.generate()`) para traducir la etiqueta principal al español.

![Etiqueta en inglés y en español](captura.png)

## Cómo correr

```bash
pip install -r extra-parcial-3/requirements.txt
python extra-parcial-3/app.py
```

## Tabla de modelos

| Identificador | Tarea | Licencia |
|---|---|---|
| google/mobilenet_v2_1.0_224 | Clasificación de imágenes | Apache-2.0 |
| Helsinki-NLP/opus-mt-en-es | Traducción automática (EN -> ES) | CC-BY-4.0 |

## Tres traducciones que salen mal y por qué

1. **tiger cat -> tigre gato:** Traduce palabra por palabra de forma literal sin contexto en español, donde corresponde "gato atigrado".
2. **cellular telephone -> teléfono celular:** Al traducir una etiqueta aislada sin oración ni contexto regional, toma un equivalente literal poco natural en el español cotidiano.
3. **espresso maker -> fabricante de espresso:** Traduce literal *maker* como "fabricante" en lugar de usar el nombre correcto del electrodoméstico en español ("cafetera espresso").
