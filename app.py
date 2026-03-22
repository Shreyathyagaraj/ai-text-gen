from transformers import pipeline
import gradio as gr

# Load model
generator = pipeline("text-generation", model="gpt2")

def generate_text(prompt):
    output = generator(prompt, max_length=100, num_return_sequences=1)
    return output[0]["generated_text"]

# UI
iface = gr.Interface(
    fn=generate_text,
    inputs=gr.Textbox(label="Enter your prompt"),
    outputs=gr.Textbox(label="Generated text"),
    title="AI Text Generator"
)

iface.launch()