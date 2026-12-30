# Ask for a full name. Remove the extra spaces at both ends and fix the capital letters.
# Print the clean name and how many characters it has.
# Check: "   bRUCE wAYNE  " gives Bruce Wayne and 11

name = input("Enter your full name:")
clean_name = name.strip().title()
print(f"Clean name: {clean_name}")
print(f"Number of characters: {len(clean_name)}")   

