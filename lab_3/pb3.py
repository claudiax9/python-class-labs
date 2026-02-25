"""
# Problema 3

Scrieti o functie `prob3 () -> tuple(list, list)`
care citeste de la tastatura un numar necunoscut de valori numerice, pe mai multe randuri.
Aceste randuri de valori vor fi stocate intr-o lista numita `input_rows`, sub forma de valori numerice.
Fiecare rand de valori reprezinta o multime de elemente.
Creati si folositi 2 functii aditionale:
- `my_union (list, list) -> list` : uneste doua multimi date sub forma de lista, returnand tot o lista
- `my_intersection (list, list) -> list` : intersecteaza doua multimi

Cu aceste functii, returnati o tupla cu doua valori, prima valoarea va reprezenta uniunea tuturor multimilor,
iar a doua va reprezenta intersectia lor.
Listele trebuie sortate descrescator.

Observatii:
- dupa parsarea unui rand de valori de input, convertiti-le inainte de a le stoca in `input_rows`
- nu este nevoie sa afisati nimic
- o multime vida este o lista fara elemente `[]`
- este garantat ca NU vor exista valori duplicate in aceeasi multime (pe scurt, nu exista valori duplicate pe acelasi rand de input)

Exemplu de executie:
Input:
```
1 3 5 7
2 6 8 7
10 16 8 7
```
Output: `tuple(list[16, 10, 8, 7, 6, 5, 3, 2, 1], list[7])`
"""

def prob3() -> tuple[list, list]: # return lista 1 - uniunea, lista 2 - intersectia
    input_rows = []
    while True:
        line = input().strip() # elimin spatiile de la inceput si sfarsit
        if not line:
            break
        values = list(map(int, line.split())) # split desparte dupa saptii si transforma in lista de siruri de caractere
                                            # map(int - convert in int pe fiecare valoare
                                            # list - transforma totul in lista
        input_rows.append(values) # adaug la lista goala pe care am creat o mai sus

    def my_union(list1: list, list2: list) -> list:
        return list(set(list1) | set(list2)) # set - transforma in multime, elimina duplicatele, | - uniune

    def my_intersection(list1: list, list2: list) -> list:
        return list(set(list1) & set(list2)) # & - interscetie

    if not input_rows:
        return ([], [])

    union_result = input_rows[0]
    intersection_result = input_rows[0]

    for i in range(1, len(input_rows)):
        union_result = my_union(union_result, input_rows[i]) # uniunea tuturor multimilor
        intersection_result = my_intersection(intersection_result, input_rows[i]) # intersectia tutror multimilor

    # sortare descrescatoare
    union_result.sort(reverse=True)
    intersection_result.sort(reverse=True)

    return (union_result, intersection_result)

print(prob3())