import gradio as gr

with gr.Blocks(title="Catálogo de 10 Componentes de Gradio") as demo:
    gr.Markdown("# Catálogo de 10 Componentes de Gradio (Actividad 1 - Parcial II)")

    with gr.Tab("1. gr.Slider"):
        s_in = gr.Slider(1, 20, value=5, step=1, label="Top-K resultados")
        s_out = gr.Markdown("Valor actual: **5**")
        s_in.change(lambda x: f"Valor actual: **{x}**", s_in, s_out)

    with gr.Tab("2. gr.Number"):
        n_in = gr.Number(value=0.7, label="Temperatura")
        n_out = gr.JSON(value={"temperatura": 0.7})
        n_in.change(lambda x: {"temperatura": x}, n_in, n_out)

    with gr.Tab("3. gr.Checkbox"):
        c_in = gr.Checkbox(value=True, label="Incluir probabilidades")
        c_out = gr.Markdown("Probabilidades: **Activadas**")
        c_in.change(lambda x: f"Probabilidades: **{'Activadas' if x else 'Desactivadas'}**", c_in, c_out)

    with gr.Tab("4. gr.Dropdown"):
        d_in = gr.Dropdown(["mobilenet_v2", "resnet50", "vit_base"], value="mobilenet_v2", label="Modelo")
        d_out = gr.Code(value='{"modelo_seleccionado": "mobilenet_v2"}', language="json")
        d_in.change(lambda x: f'{{"modelo_seleccionado": "{x}"}}', d_in, d_out)

    with gr.Tab("5. gr.Radio"):
        r_in = gr.Radio(["es", "en", "fr"], value="es", label="Idioma de salida")
        r_out = gr.Markdown("Idioma elegido: **es**")
        r_in.change(lambda x: f"Idioma elegido: **{x}**", r_in, r_out)

    with gr.Tab("6. gr.Dataframe"):
        gr.Dataframe(
            headers=["Etiqueta", "Confianza"],
            value=[["tiger cat", 0.88], ["tabby", 0.09], ["lynx", 0.02]],
            label="Tabla de predicciones"
        )

    with gr.Tab("7. gr.JSON"):
        gr.JSON({"status": "ok", "clases_top": 3}, label="Respuesta estructurada")

    with gr.Tab("8. gr.Markdown"):
        gr.Markdown("### Resumen\nEste componente renderiza **texto enriquecido** y listas.", label="Nota Markdown")

    with gr.Tab("9. gr.Code"):
        gr.Code("def clasificar(img):\n    return {'label': 'cat', 'score': 0.95}", language="python", label="Snippet")

    with gr.Tab("10. gr.HighlightedText"):
        gr.HighlightedText(
            [("El modelo detectó un ", None), ("gato atigrado", "ALTA CONFIANZA"), (" en la imagen.", None)],
            label="Entidades o segmentos resaltados"
        )

if __name__ == "__main__":
    demo.launch()
