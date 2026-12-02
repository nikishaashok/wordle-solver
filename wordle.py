def get_colours(guess, answer):
    colours = ["B", "B", "B", "B", "B"]
    leftover = list(answer)

    for i in range(5):
        if guess[i] == answer[i]:
            colours[i] = "G"
            leftover.remove(guess[i])

    for i in range(5):
        if colours[i] == "B" and guess[i] in leftover:
            colours[i] = "Y"
            leftover.remove(guess[i])

    return "".join(colours)


def filter_words(words, guess, colours):
    kept = []
    for word in words:
        if get_colours(guess, word) == colours:
            kept.append(word)
    return kept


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


words = load_words("words.txt")
print(len(words), "words loaded")

while len(words) > 1:
    guess = input("Your guess: ").lower()
    colours = input("Colours (G/Y/B): ").upper()

    if colours == "GGGGG":
        print("YAYY! Solved!")
        break

    words = filter_words(words, guess, colours)
    print(len(words), "words left")
    print(words[:10])

if len(words) == 1:
    print("The answer is", words[0])
elif len(words) == 0:
    print("No words left. Check if you typed the right colours.")
