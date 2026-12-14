def analyze_sentence(sentence):

    words = sentence.lower().split()

    print("Total number of words:", len(words))

    longest_word = max(words, key=len)

    print("Longest word:", longest_word)

    word_count = {}

    for word in words:
        word = word.strip(".,!?;:")
        if word:
            word_count[word] = word_count.get(word, 0) + 1

    print("Word Frequency:")

    for word, count in word_count.items():
        print(word, ":", count)


sentence = input("Enter a sentence: ")

analyze_sentence(sentence)