"""
Write a function that receives a single dict parameter named mapping.
This dictionary always contains a string key "start".
Starting with the value of this key you must obtain a list of objects
by iterating over mapping in the following way:
the value of the current key is the key for the next value,
until you find a loop (a key that was visited before).
The function must return the list of objects obtained as previously described. Ex:

loop({'start': 'a', 'b': 'a', 'a': '6', '6': 'z', 'x': '2', 'z': '2', '2': '2', 'y': 'start'}) will return ['a', '6', 'z', '2']
"""

def loop(mapping):
    obj_visited = set()
    obj_list = []
    c = mapping["start"] # a
    while c not in obj_visited: # c = a, nu a fost vizitat
        obj_visited.add(c) # a,  6, z, 2,
        obj_list.append(c) # a, 6, z, 2
        if c not in mapping:
            break
        c = mapping[c]
    return obj_list

print(loop({'start': 'a', 'b': 'a', 'a': '6', '6': 'z', 'x': '2', 'z': '2', '2': '2', 'y': 'start'}))