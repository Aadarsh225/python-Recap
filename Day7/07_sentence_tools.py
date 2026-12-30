# Ask for a sentence. Print the number of words, the first word, the last word,
# and the words joined with "-".
# Check: "  python is   fun " gives 3, python, fun, python-is-fun

sentence = input("Enter a sentence:")
clean_sentence = sentence.strip()
words = clean_sentence.split()
num_words = len(words)
first_word = words[0] if num_words > 0 else ""
last_word = words[-1] if num_words > 0 else ""
print(f"Number of words: {num_words}")
print(f"First word: {first_word}")
print(f"Last word: {last_word}")
joined_words = "-".join(words)
print(f"Joined words: {joined_words}")

