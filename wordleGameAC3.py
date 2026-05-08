import random
from filters import *
from graphResults import *
from collections import deque
from AC3 import *
from smartguess import *

with open ("valid-wordle-words.txt") as file:
    wordleWords = [line.strip() for line in file]

#chosenWord = random.choice(wordleWords)

with open("random5000.txt") as file:
    testWords = [line.strip() for line in file]


def runGame(chosenWord, wordleWords):
    possibleWords = wordleWords.copy()
    guesses = 6
    winGame = False
    greenLetters = {}
    yellowLetters = {}
    greyLetters = set()

    domains = domainBuilder(possibleWords)

    guess = ['_', '_', '_', '_', '_']

    ##print("Hi, welcome to WORDLE, guess the 5 letter word!")

    for i in range(guesses):
        guessesTaken = i + 1
        ##print(f"\nYou have {guesses - i} guesses\n\nCurrent word = {' '.join(guess)}")
        #myguess = input("Enter your guess: ")
        #myguess = random.choice(possibleWords)
        myguess = smartGuess(possibleWords)
        ##print(f"There are {len(possibleWords)} possibilities, My guess is: {myguess}")

        ##while (myguess not in wordleWords):
            ##myguess = input("Not a valid guess\nEnter your guess: ")
        
        if myguess == chosenWord:
            winGame = True
            ##print(f"Congrats! The word is : {chosenWord}")
            ##print(f"\nYou took {guessesTaken} guesses")
            return guessesTaken

        for j in range(len(myguess)):
            currentLetter = myguess[j]

            if currentLetter == chosenWord[j]:
                guess[j] = currentLetter
                greenLetters[j] = currentLetter #let the ai know this is correct
            else:
                for k in range(len(chosenWord)):
                    if currentLetter == chosenWord[k]:
                        if j not in yellowLetters:
                            yellowLetters[j] = set()
                        yellowLetters[j].add(currentLetter) #add letters that are
                        ##print(f"\n{currentLetter} is somewhere in the word")
                        break
                else:
                    greyLetters.add(currentLetter)
        filterLettersByGuess(domains, greyLetters, greenLetters, yellowLetters)
        queue = initializeQueue()
        AC3(queue ,domains, possibleWords)
        possibleWords = updateWordList(domains, possibleWords)
        domains = domainBuilder(possibleWords)

    if winGame == False:
        ##print(f"You ran out of guesses, word is: {chosenWord}!")
        return 7

results = []
for chosenWord in testWords:
    results.append(runGame(chosenWord, wordleWords))

plot(results, "v2")