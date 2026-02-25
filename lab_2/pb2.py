# Write a script that reads a string,
# then builds in memory and displays on the screen the string of characters
# obtained from the read string by removing all characters that are not letters.

input_string = input("Enter your text: ")

filtered_string = "".join(char for char in input_string if char.isalpha())

print("Filtered string:", filtered_string)