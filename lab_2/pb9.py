# Write a script that converts a string of characters
# written in UpperCamelCase into lowercase_with_underscores.

import re

def camel_to_snake(text):
    s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', text)
    s2 = re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1)
    return s2.lower()

test_inputs = ["UpperCamelCase", "MyLibraryProject", "SimpleGUI", "JSONParser"]

for item in test_inputs:
    print(f"{item} : {camel_to_snake(item)}")