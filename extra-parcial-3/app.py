import gradio as gr
import torch
from transformers import (
    AutoImageProcessor,
    AutoModelForImageClassification,
    AutoModelForSeq2SeqLM,
    AutoTokenizer,
)

IMG_MODEL_ID = "google/mobilenet_v2_1.0_224"
TR_MODEL_ID = "Helsinki-NLP/opus-mt-en-es"

image_processor = AutoImageProcessor.from_pretrained(IMG_MODEL_ID)
image_model = AutoModelForImageClassification.from_pretrained(IMG_MODEL_ID)
image_model.eval()

tokenizer = AutoTokenizer.from_pretrained(TR_MODEL_ID)
translator = AutoModelForSeq2SeqLM.from_pretrained(TR_MODEL_ID)
translator.eval()


def traducir_en_a_es(texto: str) -> str:
    limpio = texto.replace("_", " ").strip()
    inputs = tokenizer(limpio, return_tensors="pt", padding=True)
    with torch.no_grad():
        generated_ids = translator.generate(**inputs, max_new_tokens=60)
    return tokenizer.decode(generated_ids[0], skip_special_tokens=True)


def clasificar_y_traducir(imagen):
    if imagen is None:
        return "Sin imagen", "Sin traducción", {}

    inputs = image_processor(images=imagen, return_tensors="pt")
    with torch.no_grad():
        outputs = image_model(**inputs)
        probs = torch.softmax(outputs.logits, dim=-1)[0]

    top_probs, top_indices = torch.topk(probs, k=3)
    top_en = image_model.config.id2label[top_indices[0].item()]
    top_es = traducir_en_a_es(top_en)

    scores_en = {
        image_model.config.id2label[idx.item()]: float(prob.item())
        for prob, idx in zip(top_probs, top_indices)
    }
    return top_en, top_es, scores_en


demo = gr.Interface(
    fn=clasificar_y_traducir,
    inputs=gr.Image(type="pil", label="Sube una foto (sin personas)"),
    outputs=[
        gr.Textbox(label="Etiqueta más probable (EN)"),
        gr.Textbox(label="Traducción al español (ES)"),
        gr.Label(num_top_classes=3, label="Top 3 en inglés"),
    ],
    title="Clasificador MobileNetV2 + Traductor EN -> ES",
    description="Clasifica imágenes con MobileNetV2 y traduce la etiqueta principal con Helsinki-NLP/opus-mt-en-es.",
)

if __name__ == "__main__":
    demo.launch()
