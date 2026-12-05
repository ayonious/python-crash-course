# Chapter 3 · Write functions and organize modules

## How to run

From this topic folder, run `python3 word_counter.py`. On Windows, run `py -3 word_counter.py`.

Enter `test test code`. The counter prints `test: 2` and `code: 1`.

## Practice

- Open the Python prompt from this folder, import the reusable function with `from word_counts import count_words`, and try `count_words("test test code")`.
- Compare the returned dictionary with the script's printed output.
- Try importing `word_counter` from the prompt. The main guard keeps the input prompt from running on import.
