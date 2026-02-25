"""
# Problema 4

Scrieti o functie `prob4 () -> None` care citeste de la tastatura doua numere `count` si `sum`.
Folosind o abordare de tip _functional programming_ (in care o lista este generata in mod automat,
prin sintaxa `RESULT for LOOP if CONDITION else ACTION`,
altfel numita si _list comprehension_),
afisati primele `count` perechi de numere (o pereche are doua elemente)
care, adunate, dau ca rezultat valoarea `sum`.

Observatii:
- perechile vor fi `tuple`

Exemplu de executie:
Input: `10 100`
Output: `[(1, 99), (2, 98), (3, 97), (4, 96), (5, 95), (6, 94), (7, 93), (8, 92), (9, 91), (10, 90), (11, 89)]`
"""

def prob4() -> None: # nu returneaza, afiseaza doar rezultatul
    count, total = map(int, input("Input: ").split())
    pairs = [(x, total - x) for x in range(1, count + 1)]
    print(pairs)

prob4()