# Type the broken code below, run it, and fix one error at a time. Write a comment beside each fix saying what was wrong.
# The correct output is:
# Last letter: n
# Length: 6
# First three: pyt
# Hello, python!
# Python
#
# word = "python"
# print("Last letter:", word[6])
# print("Length: " + len(word))
# print("First three:", word[1:3])
# print("Hello, {word}!")
# word[0] = "P"
# print(word)

# FIXED CODE
word = "python"
print("Last letter:", word[-1])  # Fixed: Changed index from 6 to -1 to get the last letter
print("Length:", len(word))  # Fixed: Removed concatenation with string and used comma to print length
print("First three:", word[:3])  # Fixed: Changed slice from [1:3] to [:3] to get the first three letters
print(f"Hello, {word}!")  # Fixed: Used f-string for proper variable interpolation
word = "P" + word[1:]  # Fixed: Reassigned word to a new string with the first letter capitalized
print(word)  # Fixed: Now prints the modified word with the first letter capitalized

