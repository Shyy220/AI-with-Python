LEXICON = {
    "delicious": 3, "great": 3, "tasty": 2, "kind": 2, "fresh": 2, "good": 2,
    "cold": -2, "slow": -1, "bad": -2, "rude": -2, "burnt": -2, "awful": -3,
}
NEGATIONS = {"not", "never", "no"}
PUNCTUATION = ".,!?;:\"'()"

TEST_COMMENTS = [
    ("The pasta was delicious and the staff were kind", "HAPPY"),
    ("The queue was slow and the juice was awful", "UNHAPPY"),
    ("Not good, the rice was cold", "UNHAPPY"),
    ("Not bad at all, I will come again", "HAPPY"),
    ("Lunch is at 1 pm on Fridays", "OK"),
    ("Great, they ran out of food again", "UNHAPPY"),
]


def clean_words(comment):
    words = []
    for raw_word in comment.split():
        cleaned = raw_word.lower().strip(PUNCTUATION)
        if cleaned:
            words.append(cleaned)
    return words


print("\nPART 1: Clean words")
print(clean_words("Not good, the rice was cold!"))


def comment_score(comment):
    score = 0
    flip = False
    for word in clean_words(comment):
        if word in NEGATIONS:
            flip = True
        elif word in LEXICON:
            points = LEXICON[word]
            if flip:
                score += -points
                flip = False
            else:
                score += points
    return score


print("\nPART 2: Score")
print(comment_score("Not good, the rice was cold!"))


def mood(comment):
    score = comment_score(comment)
    if score >= 1:
        return "HAPPY"
    elif score <= -1:
        return "UNHAPPY"
    return "OK"


print("\nPART 3: Mood")
print(mood("The pasta was delicious and the staff were kind"))


print("\nPART 4: Test all comments")
mistakes = 0
for comment, expected in TEST_COMMENTS:
    actual = mood(comment)
    score = comment_score(comment)
    if actual != expected:
        mistakes += 1
    print(f"{actual} {score} {comment}")

print(f"Mistakes: {mistakes} out of {len(TEST_COMMENTS)}")
