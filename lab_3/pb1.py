"""
Problema 1
Scrieti o functie prob1 () -> list[int] care citeste de la tastatura un parametru n si va afisa un rezultat.
Acest numar va fi dat ca parametru unei alte functii prob1_la_patrat (int) -> int,
definitia in cadrul functiei prob1, sub forma de functie lambda.
Aceasta functie va lua o valoare x si va returna valoarea x * x.

Folosind aceasta functie prob1_la_patrat (int) -> int,
functia prob1 va construi o lista cu primele n patrate din primele n numere naturale [1, n].
La final, functia va afisa aceasta lista, folosind _ drept separator pentru elementele din lista.

Observatii:
ridicarea la puterea a doua trebuie facut printr-o functie lambda
lista trebuie construita, apoi afisata

Exemplu de executie:
Input: 5
Output: 1_4_9_16_25
"""

def prob1() -> list[int]: # return lista de intregi
    n = int(input("Input: ")) # convert input la int
    prob1_la_patrat = lambda x: x * x # functie lambda
    # construiesc lista cu patratele de la 1 la n
    lista_patrate = [prob1_la_patrat(i) for i in range(1, n + 1)]
    print("_".join(str(x) for x in lista_patrate)) # transform numerele in text unite prin _
    return lista_patrate

prob1()