import gradio as gr
import math

documents = [
    "Python is easy to learn",
    "Python is fun and useful",
    "Java is a programming language",
    "Python is used for AI"
]

def search_engine(search, ranker):

    results = []

    for doc in documents:

        words = doc.lower().split()

        query = search.lower()

        count = words.count(query)

        if ranker == "COUNT":
            score = count

        elif ranker == "TF":
            score = count/len(words)

        else:
            total_docs = len(documents)

            df = 0

            for d in documents:
                if query in d.lower().split():
                    df += 1

            tf = count/ len(words)

            idf = math.log(
                (total_docs + 1)/ (df + 1)
            ) + 1

            score = tf * idf

        results.append((score, doc))

    results.sort(reverse=True)

    output = ""

    for score, doc in results:

        if score > 0:
            output += doc + "- Score: "
            output += str(round(score, 3)) + "\n"

    if output == "":
        output = "No results found!"
    return output

app = gr.Interface(

    fn = search_engine,

    inputs = [
        gr.Textbox(label="Enter Search Word"),

        gr.Radio(
            choices = ["COUNT", "TF", "TF-IDF"],
            label = "Select Ranker",
            value = "COUNT"
        )
    ],

    outputs = gr.Textbox(label = "Search Results"),

    title = "My simple search engine!"

)

app.launch()


  