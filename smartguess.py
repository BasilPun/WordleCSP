#we want to take a smart guess instead of a random one
#A good strat with word guessing games is usually guessing vowels first because they are common. Using this logic, lets build a function to count most common letter remaining 
#in wordset and rank the letters appearance. After, we will try to match top letters to a word that can eliminate most common letters. -> choose most likely strat

def rankLetters(candidates):
    letterSet = {}

    for word in candidates:
        for letter in word:
            if letter not in letterSet:
                letterSet[letter] = 1
            else:
                letterSet[letter] = letterSet[letter] + 1
    return letterSet

def findSuitableWord(candidates, letterSet):
    bestWord = None
    bestScore = 0

    for word in candidates:
        points = 0
        for letter in set(word): #for no repeats, use set
            points = points + letterSet.get(letter, 0) #if the letter not in letterSet, 0 points.

        if points > bestScore: 
            bestScore = points
            bestWord = word

    return bestWord

def smartGuess(candidates):
    letterSet = rankLetters(candidates)
    guess = findSuitableWord(candidates, letterSet)

    return guess


