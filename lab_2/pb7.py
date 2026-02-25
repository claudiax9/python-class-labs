# Write a function that extract a number from a text
# (for example if the text is "An apple is 123 USD",
# this function will return 123,
# or if the text is "abc123abc" the function will extract 123).
# The function will extract only the first number that is found.

import re

def extract_first_number(text):
    match = re.search(r'\d+', text)

    if match:
        return int(match.group())

    return None

print(extract_first_number("An apple is 123 USD"))  # output: 123
print(extract_first_number("abc123abc"))  # output: 123
print(extract_first_number("Phone: 0744 and 0755"))  # output: 744