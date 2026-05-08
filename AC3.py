from collections import deque

def initializeQueue():
    queue = deque()

    # creating 20 nodes. each node connected to all other 4 nodes as if 1 gets a clue, others are affected.
    for i in range(5):
        for j in range(5):
            if i!= j:
                queue.append((i,j))
    return queue

def domainBuilder(candidates):
    domains = { #domains for each node
        0: set(),
        1: set(),
        2: set(),
        3: set(),
        4: set()
    }

    for word in candidates:
        for i in range(5): #take letter 1, 2, 3 and so on for each node respectively.
            domains[i].add(word[i])

    return domains




def revise(domains, i, j, candidates):
    removed = False

    for letter in set(domains[i]):
        consistent = False
        for word in candidates:
            if word[i] == letter and (word[j] in domains[j]):
                consistent = True #this combination is good
                break
        if not consistent:
            domains[i].discard(letter) #no combination of these letters, remove it.
            removed = True
    return removed


def AC3(queue, domains, candidates):
    while len(queue) != 0:
        (i, j) = queue.popleft()
    
        revised = revise(domains, i, j, candidates)
        if revised == True:

            if len(domains[i]) == 0:
                return False #if a domain is ever empty, we are doomed. error.

            for k in range(5):
                if k != i and k != j:
                    queue.append((k,i))
    return True


def updateWordList(domains, candidates):
    results = []

    for word in candidates:
        valid = True
        for i in range(5):
            if word[i] not in domains[i]:
                valid = False
                break
        if valid: 
            results.append(word)
    return results