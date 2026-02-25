"""
Compare two dictionaries without using the operator "==" returning True or False.
(Attention, dictionaries must be recursively covered because they can contain other containers,
such as dictionaries, lists, sets, etc.)
"""

def comparator(a, b):
    if a.keys() != b.keys():
        return 0

    for key in a: # a si b au aceleasi key
        a1 = a[key] # a['a'] a['b']
        b1 = b[key] # b['a'] b['b']

        if isinstance(a1, dict) and isinstance(b1, dict):
            if not comparator(a1, b1):
                return 0
        elif isinstance(a1, (list, set, tuple)) and isinstance(b1, (list, set, tuple)):
            if sorted(a1) != sorted(b1):
                return 0
        else:
            if a1 != b1:
                return 0
    return 1

a = {
    'a': 1,
    'b': 2,
    'c': 3,}
b = {
    'a': 1,
    'b': 2,
    'c': 3,}

print(comparator(a,b))
