#returns wordset w no grey letters.
def filterGrey(wordSet, greyLetters):
    result = []

    for word in wordSet:
        valid = True

        for letter in word:
            if letter in greyLetters:
                valid = False
                break
        if valid:
            result.append(word)

    return result

#remove all words that are not the right word @ the right position
def filterGreen(wordSet, greenLetters):
    result = []

    for word in wordSet:
        valid = True

        for index, letter in greenLetters.items():
            if word[index] != letter:
                valid = False
                break
        if valid:
            result.append(word)
    return result

def filterYellow(wordSet, yellowLetters):
    result = []

    for word in wordSet:
        valid = True

        for index, letters in yellowLetters.items():
            for letter in letters:
                if letter not in word:
                    valid = False
                    break
                elif word[index] == letter:
                    valid = False
                    break
        if valid:
            result.append(word)
    return result

def filterPossibilities(wordSet, greyLetters, greenLetters, yellowLetters):
    wordSet = filterGrey(wordSet, greyLetters)
    wordSet = filterGreen(wordSet, greenLetters)
    wordSet = filterYellow(wordSet, yellowLetters)

    return wordSet
        
#for AC3    
def filterLettersByGuess(domains, greyLetters, greenLetters, yellowLetters):
    for index, letter in greenLetters.items():
        domains[index] = {letter} #correct, lock in

    
    for letter in greyLetters:
        for i in range(5):
            domains[i].discard(letter) #remove all of this letter

    for index, letters in yellowLetters.items():
        for letter in letters:
            domains[index].discard(letter)
