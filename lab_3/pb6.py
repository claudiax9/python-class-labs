"""
# Problema 6

Scrieti o functie `prob6() -> None` care citeste de la tastatura doua numere, `rows` si `columns`,
dupa care o matrice cu `rows` x `columns` elemente numerice.
Problema va modifica matricea astfel incat liniile **pare** sa contina doar numere pare,
iar liniile **impare** doar numere impare. In locul numerelor care nu sunt corecte
(de exemplu, numere impare pe linii pare) se va pune string-ul `"X"`.

Observatie:
- 20 >= `rows` >= 2
- 20 >= `columns` >= 2
- liniile sunt indexate de la 0 la `rows-1`

Exemplu de executie:
Input
```
5 4
1 2 3 4 5
2 3 4 5 6
2 3 4 5 6
1 2 3 4 5
```
Output
```
X 2 X 4 X
X 3 X 5 X
2 X 4 X 6
1 X 3 X 5
```
"""

def prob6() -> None:
    rows, columns = map(int, input().split()) # citesc 2 numere despartite prin spatii, randuri coloane
    matrice = [] # lista goala cu toate liniile matricii

    for rows in range(rows):  # bucla se repeta pentru fiecare linie
        linie = list(map(int, input().split()))
        matrice.append(linie) # adaug linia la matrice

    for i in range(rows): # parcurg fiecare linie
        for j in range(columns): # fiecare element din linie
            val = matrice[i][j]
            if i % 2 == 0: # daca linia e para si elementul nu e par, pun X
                if val % 2 != 0:
                    matrice[i][j] = "X"
            else:
                if val % 2 == 0: # la fle doar ca linie impara
                    matrice[i][j] = "X"

    for linie in matrice: # transform toate elementele in text si unesc intr un sir de caractere
        print(" ".join(str(x) for x in linie))

prob6()