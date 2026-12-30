# Type the broken code below, run it, and fix one error at a time. Write a comment beside each fix saying what was wrong.
# The correct output is:
# Name: [bruce wayne]
# Upper: BRUCE WAYNE
# First word: bruce
# Joined: bruce-wayne
# Letter a: 1
#
# name = "  bruce wayne  "
# name.strip()
# print("Name: [" + name + "]")
# print("Upper:", name.upper)
# words = name.split
# print("First word:", words[0])
# print("Joined:", words.join("-"))
# print("Letter a:", name.count(a))

# FIXED CODE
name = "  bruce wayne  "
name = name.strip()  # Fixed: Assigned the stripped value back to name to remove leading and trailing spaces
print("Name: [" + name + "]")
print("Upper:", name.upper())  # Fixed: Added parentheses to call the upper() method
words = name.split()  # Fixed: Added parentheses to call the split() method
print("First word:", words[0])
print("Joined:", "-".join(words))  # Fixed: Used "-".join() to join the words with a hyphen
print("Letter a:", name.count("a"))  # Fixed: Added quotes around 'a' to count the occurrences of the letter 'a'


