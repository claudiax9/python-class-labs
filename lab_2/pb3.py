# Write a script where you process 2 strings, x and y.
# The strings consist of words (lowercase letters) separated by spaces.
# Determine how many words in x are prefixes of any word in y.

x = "cat house book sun"
y = "catalogue household sunshine bookshelf apple"

words_x = x.split()
words_y = y.split()
count = 0

for word_x in words_x:
    if any(word_y.startswith(word_x) for word_y in words_y):
        count += 1
        print(f"Match found: '{word_x}' is a prefix in string y\n")

print(f"Total words from x that are prefixes in y: {count}")