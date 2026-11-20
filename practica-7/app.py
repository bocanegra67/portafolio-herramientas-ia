import gradio as gr
from transformers import pipeline


clasificador = pipeline(
    "image-classification",
    model="google/mobilenet_v2_1.0_224",
)


def clasificar(imagen):
    predicciones = clasificador(imagen, top_k=3)
    return {
        prediccion["label"]: prediccion["score"]
        for prediccion in predicciones
    }


demo = gr.Interface(
    fn=clasificar,
    inputs=gr.Image(type="pil"),
    outputs=gr.Label(num_top_classes=3),
)

demo.launch()