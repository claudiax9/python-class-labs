# Write a function that counts how many words exists in a text.
# A text is considered to be form out of words that are separated by only ONE space.
# For example: "I have Python exam" has 4 words.

def count_words(text):
    if not text:
        return 0

    words = text.split(" ")
    return len(words)

text_input = "I have Python exam"
result = count_words(text_input)

print(f"The text has {result} words.")