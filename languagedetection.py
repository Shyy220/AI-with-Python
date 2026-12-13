from collections import Counter
import math

def make_chunks(text):

    text = text.lower()
    text = "".join(ch for ch in text if ch.isalpha())

    chunks = []

    for i in range(len(text) - 2):
        chunks.append(text[i:i+3])

    return Counter(chunks)

languages = {

    "English": "hello how are you good morning thank you",

    "Spanish": "hola como estas buenos dias gracias amigo",

    "French": "bonjour comment allez vous merci mon ami"

}

def compare(a,b):

    common = set(a) & set(b)

    total = sum(a[x] & b[x] for x in common)

    first = math.sqrt(sum(x*x for x in a.values()))

    second = math.sqrt(sum(x*x for x in b.values()))

    if first == 0 or second == 0:
        return 0

    return total / (first * second)

def detect_language(text):

    my_chunks = make_chunks(text)

    scores = {}

    for language, example in languages.items():

        fingerprint = make_chunks(example)

        scores[language] = compare(my_chunks, fingerprint)
    best = max(scores, key=scores.get)

    if scores[best] < 0.15:
        return "Unknown"

    return best

sentence = input("Enter a sentence:")

answer = detect_language(sentence)

print("Detected language:", answer)
    

    
