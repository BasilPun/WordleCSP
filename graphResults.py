import matplotlib.pyplot as plt

def plot(results, version):
    counts = [results.count(i) for i in range(1, 8)] #count how many times each number appears
    bars = plt.bar(range(1,8), counts, edgecolor = 'black') #bar graph of count against 1-7 range

    for i in range(len(bars)):
        bar = bars[i]
        count = counts[i]

        #place text of count above the graph
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(), 
            str(count), ha='center', va='bottom')
    
    plt.xlabel('Guesses Taken')
    plt.ylabel('Number of Words')
    plt.title(f'Wordle CSP Solver {version} with 5000 words')
    plt.xticks(range(1, 8), ['1', '2', '3', '4', '5', '6', 'Failed'])

    plt.show()
        


