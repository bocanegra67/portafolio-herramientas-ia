# Actividad 1 — Parcial II: Diez componentes de Gradio

Catálogo interactivo en `app.py` usando `gr.Blocks` y `gr.Tab` (sin reutilizar `gr.Image`, `gr.Label` ni `gr.Textbox`).

![Captura 1 de la app catálogo](captura%20(1).png)
![Captura 2 de la app catálogo](captura%20(2).png)
![Captura 3 de la app catálogo](captura%20(3).png)

## Tabla de componentes

| # | Componente | Entrada o salida | Para qué sirve | En qué proyecto de IA lo usarías | Ejemplo de código |
|---|---|---|---|---|---|
| 1 | gr.Slider | Entrada | Elegir un número deslizando una barra | Ajustar `top_k` o umbral de confianza en un modelo | `gr.Slider(1, 20, value=5, label="Top-K")` |
| 2 | gr.Number | Entrada | Ingresar un valor numérico exacto | Definir la temperatura o learning rate de una prueba | `gr.Number(value=0.7, label="Temperatura")` |
| 3 | gr.Checkbox | Entrada | Activar o desactivar una opción booleana | Mostrar o ocultar probabilidades o logs de depuración | `gr.Checkbox(value=True, label="Mostrar scores")` |
| 4 | gr.Dropdown | Entrada | Seleccionar una opción de una lista desplegable | Elegir qué modelo o dataset evaluar en la interfaz | `gr.Dropdown(["mobilenet_v2", "resnet50"], label="Modelo")` |
| 5 | gr.Radio | Entrada | Elegir una única opción mutuamente excluyente | Seleccionar el idioma de salida de una traducción | `gr.Radio(["es", "en"], value="es", label="Idioma")` |
| 6 | gr.Dataframe | Salida | Mostrar datos tabulares con filas y columnas | Presentar top predicciones y porcentajes ordenados | `gr.Dataframe(headers=["Clase", "Score"])` |
| 7 | gr.JSON | Salida | Mostrar datos estructurados en formato JSON | Inspeccionar respuestas crudas de una API o modelo | `gr.JSON({"ok": True}, label="Salida JSON")` |
| 8 | gr.Markdown | Salida | Renderizar texto con formato Markdown | Mostrar explicaciones, títulos o resúmenes generados | `gr.Markdown("### Resultado listo")` |
| 9 | gr.Code | Salida | Mostrar código o texto técnico formateado | Exponer un fragmento de código o prompt generado | `gr.Code("print('hola')", language="python")` |
| 10 | gr.HighlightedText | Salida | Resaltar fragmentos de texto con etiquetas | Marcar palabras clave, entidades o confianza por token | `gr.HighlightedText(label="Resaltado")` |

## Cómo ejecutar

```bash
python extra-parcial-2/app.py

