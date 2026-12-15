import gradio as gr
import random

sentences = [
    "I love playing",
    "I love football",
    "I love playing",
    "I like playing",
    "I like football",
    "How are you?",
    "How are things?",
    "Football is easy",
    "Playing is fun",
]
# Step 2 Create word counts
bigram = {}
trigram = {}

for sentence in sentences:
    words = sentence.lower().split()

    for i in range(len(words) - 1):
        word = words[i]
        next_word = words[i + 1]

        if word not in bigram:
            bigram[word] = {}

        if next_word not in bigram[word]:
            bigram[word][next_word] = 0

        bigram[word][next_word] += 1

    #Count two words followed by another word
    for i in range(len(words) - 2):
        two_words = words[i] + " " +words[i + 1]
        next_wird = words[i + 2]

        if two_words not in trigram:
            trigram[two_words] ={}

        if next_word not in trigram[two_words]:
            trigram[two_words][next_word] += 1

#Step 3: Predct the next word
def predict_word(sentence, method):

    words = sentence.lower().split()

    if len(words) == 0:
        return "Please type something!"

    #First check two previous words
    if len(words) >= 2:
        key = words[-2] + " " + words[-1]

        if key in trigram:
            choices = trigram[key]

        else:
            choices = bigram.get(words[-1], {})

    else:
        choices = bigram.get(words[-1],  {})

    if not choices:
        return "No suggestion found!"

    #Step 4 : Greedy or random
    if method == "Greedy":
        suggestion = max(choices, key=choices.get)
    else:
        suggestions = random.choice(list(choices.keys()))

    # Step 5: Calculate percentages
    total = sum(choices.values())

    result = "Suggested word:" + suggestion + "\n\n"

    result += "Word counts and percentages: \n"

    for word, count in choices.items():
        percentages = (count/total) * 100

        result += word + " = " + str(count)
        result += " (" + str(round(percentages, 2)) + "%)\n"

    return result

#Step 6: Create Gradio Webpage
demo = gr.Interface(
    fn=predict_word,

    inputs = [
        gr.Textbox(
            label = "Type your sentence",
            placeholder = "Example: I love"
        ),
        gr.Radio(
            ["Greedy", "Random"],
            label = "Choose prediction method",
            value = "Greedy"
        )
    ],

    outputs = gr.Textbox(label = "Next Word Suggestion"),

    title = "My next word predictor",

    description = "Type a sentence and predict the next word!"
)

demo.launch()



