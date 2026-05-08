import random

with open("valid-wordle-words.txt") as file:
    wordleWords = [line.strip() for line in file]

randomSample = random.sample(wordleWords, 5000)

with open("random5000.txt", "w") as file:
    for word in randomSample:
        file.write(word + "\n")

print("Done!")