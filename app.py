import gradio as gr
from summarizer import summarize_website

gr.Interface(
    fn=summarize_website,
    inputs=gr.Textbox(label="Enter a website URL", placeholder="https://example.com"),
    outputs=gr.Markdown(label="Summary"),
    title="AI Website Summarizer",
    description="Enter a website URL, and the AI will provide a short, friendly summary of its contents.",
).launch()