import gradio as gr

word_scores = {
    "love": 2,
    "happy": 2,
    "good": 1,
    "bad":-1,
    "hate": -2,
    "terrible": -2
}

def analyze_sentiment(message):

    words = message.lower().split()

    score = 0

    for word in words:

        if word in word_scores:
            score += word_scores[word]

    if score > 0:
        result = "Positive"

    elif score < 0:
        result = "negative"

    else:
        result = "neutral"

    return result

app = gr.Interface(
    fn = analyze_sentiment,
    inputs = gr.Textbox(label="Enter Your Messge"),
    outputs = gr.Textbox(label="Sentimental Result"),
    title = "NLP Sentiment Analyzer",
    description = "Check whether your message is Postive, Negative, or Neutral "
)

app.launch()
