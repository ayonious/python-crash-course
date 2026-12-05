def count_words(text):
    word_counts = {}

    for word in text.lower().split():
        word = word.strip(".,!?;:")
        if word:
            word_counts[word] = word_counts.get(word, 0) + 1

    return word_counts
