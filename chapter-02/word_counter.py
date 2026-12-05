text = input("Enter a sentence: ")
word_counts = {}

for word in text.lower().split():
    word = word.strip(".,!?;:")
    if word:
        word_counts[word] = word_counts.get(word, 0) + 1

for word in sorted(word_counts, key=word_counts.get, reverse=True):
    print(f"{word}: {word_counts[word]}")


# input
# Enter a sentence: Hello, world! Hello, Python!
# output
# hello: 2
# world: 1
# python: 1