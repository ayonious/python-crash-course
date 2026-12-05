from word_counts import count_words


def main():
    text = input("Enter a sentence: ")
    word_counts = count_words(text)

    for word in sorted(word_counts, key=word_counts.get, reverse=True):
        print(f"{word}: {word_counts[word]}")


if __name__ == "__main__":
    main()
