PETS = ["hamster", "rabbit", "parrot", "goldfish", "turtle", "puppy", "kitten", "guinea pig"]
MAX_FIXES = 2
TEST_SEARCHES = [
    ("hamst", "hamster"),
    ("rabit", "rabbit"),
    ("parott", "parrot"),
    ("gold fish", "goldfish"),
    ("puppy", "puppy"),
    ("pig", "guinea pig"),
]


def edit_distance(a, b):
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        table[i][0] = i
    for j in range(len(b) + 1):
        table[0][j] = j
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            table[i][j] = min(
                table[i - 1][j] + 1,
                table[i][j - 1] + 1,
                table[i - 1][j - 1] + cost,
            )
    return table[len(a)][len(b)]


print("\nPART 1: Edit distance")
print(edit_distance("cat", "cat"), edit_distance("rabit", "rabbit"))


def closest(search):
    matches = []
    for pet in PETS:
        matches.append((edit_distance(search, pet), pet))
    matches.sort()
    return matches[0]


print("\nPART 2: Closest pet")
print(closest("parott"))


def did_you_mean(search):
    dist, pet = closest(search)
    if dist <= MAX_FIXES:
        return pet
    return "no match"


print("\nPART 3: Did you mean?")
print(did_you_mean("hamst"), "|", did_you_mean("elephant"))


print("\nPART 4: Test all searches")
mistakes = 0
for search, wanted in TEST_SEARCHES:
    answer = did_you_mean(search)
    if answer != wanted:
        mistakes += 1
    print(f"{answer} <- {search}")

print(f"Mistakes: {mistakes} out of {len(TEST_SEARCHES)}")
