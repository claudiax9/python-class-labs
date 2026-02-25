"""
Write a function that receives a variable number of sets
and returns a dictionary with the following operations from all sets two by two:
reunion, intersection, a-b, b-a.
The key will have the following form: "a op b",
where a and b are two sets, and op is the applied operator: |, &, -.
Ex:

{1,2}, {2, 3} =>
{
    "{1, 2} | {2, 3}":  {1, 2, 3},
    "{1, 2} & {2, 3}":  { 2 },
    "{1, 2} - {2, 3}":  { 1 },
    ...
}
"""

def operatii(*args): # primeste un nr variabil de multimi
    dictionar = {}
    for i in range(len(args)):
        for j in range(i + 1, len(args)):
            a = args[i]
            b = args[j]
            dictionar[f"{a} | {b}"] = a | b
            dictionar[f"{a} & {b}"] = a & b
            dictionar[f"{b} - {a}"] = b - a
            dictionar[f"{a} - {b}"] = a - b
    return dictionar

c = operatii({1,2}, {3,4}, {5,6,7})
for k, v in c.items():
    print(f"{k} : {v}")