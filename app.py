from transformers import pipeline
import gradio as gr

## loading model
generator=pipeline("text-generation", model="gpt2")

## generating story
def generate_story(prompt, story_type):
    
    if story_type=="Space":
        prompt="Space story: "+prompt
        temp=0.8

    elif story_type=="Horror":
        prompt="Horror story: "+prompt
        temp=1.0

    else:
        prompt="Motivational story: "+prompt
        temp=0.7

    result=generator(
        prompt,
        max_length=250,
        num_return_sequences=1,
        temperature=temp
    )

    return result[0]["generated_text"]

# ---------------- GRADIO UI ----------------
with gr.Blocks() as app:
    gr.Markdown("# ✨ AI Story Generator (GPT-2)")

    prompt_input = gr.Textbox(label="Enter your story prompt")

    story_type = gr.Radio(
        ["Space", "Horror", "Motivation"],
        label="Select Story Type"
    )

    btn = gr.Button("Generate Story")

    output = gr.Textbox(label="Generated Story")

    btn.click(
        generate_story,
        inputs=[prompt_input, story_type],
        outputs=output
    )

# Launch app
app.launch()