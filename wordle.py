# Wordle solver
# colours: G = green, Y = yellow, B = grey


def get_colours(guess, answer):
    colours = ["B", "B", "B", "B", "B"]   # start all grey
    leftover = list(answer)               # answer letters not matched yet

    # Pass 1: greens
    for i in range(5):
        if guess[i] == answer[i]:
            colours[i] = "G"
            leftover.remove(guess[i])     # cross it off

    # Pass 2: yellows
    for i in range(5):
        if colours[i] == "B" and guess[i] in leftover:
            colours[i] = "Y"
            leftover.remove(guess[i])

    return "".join(colours)


def filter_words(words, guess, colours):
    kept = []
    for word in words:
        # pretend this word is the answer: would the guess get the same colours?
        if get_colours(guess, word) == colours:
            kept.append(word)
    return kept


# tests
print(get_colours("cater", "crane"))   # GYBYY
print(get_colours("crane", "crane"))   # GGGGG
print(get_colours("pilot", "crane"))   # BBBBB
print(get_colours("speed", "abide"))   # BBYBY

words = ["crane", "chose", "cider", "close", "cheek", "civet", "coped", "clone"]
print(filter_words(words, "crane", "GBBBY"))   # ['cheek', 'civet', 'coped']

f = open("wordle-answers-alphabetical.txt")        # open the file
text = f.read()              # read the whole thing into one big string
f.close()                    # close it when done

lines = text.split("\n")     # cut the string at every new line → a list

def load_words(filename):
    f = open(filename)
    text = f.read()
    f.close()

    words = []
    for line in text.split("\n"):
        line = line.strip().lower()
        if len(line) == 5:
            words.append(line)
    return words
