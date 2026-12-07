import gradio as gr

foods = ["pizza", "burger", "pasta", "apple", "sandwich"]

def check_spelling(word):

    word = word.lower()

    if word == "piza":
        return "Did you mean pizza?"

    elif word == "burgr":
        return "Did you mean burger?"

    elif word == "aple":
        return "Did you mean apple?"
    
    elif word == "past":
        return "Did you mean pasta?"

    elif word == "sandwch":
        return "Did you mean sandwich?"

    elif word in foods:
        return "Correct spelling! " + word

    else:
        return "Sorry! No suggestions found."

with gr.Blocks() as app:

    gr.Markdown("# AI Food Spell Checker")

    gr.Markdown("Enter a food name and check irs spelling.")

    word = gr.Textbox(
        label = "Enter food name",
        placeholder = "Example: piza"
    )

button = gr.Button("Check Spelling")

result = gr.Textbox(label = "Result")

button.click(
    fn = check_spelling,
    inputs = word,
    outputs = result
)

app.launch()