# Ask for a sentence and print how many vowels (a, e, i, o, u) it has. Count capital vowels too.
# Hint: use lower() first, then count() once for each vowel.
# Check: Apples And Oranges gives 6


sentence = input("Enter a sentence:")
vowels = "aeiou"
count = 0
for vowel in vowels:
    count += sentence.lower().count(vowel)
print(f"Number of vowels: {count}")
