"""
# Problema 5

Scrieti o functie `prob5() -> None` care implementeaza un mecanism dinamic de control al unei liste.
Intr-o bucla infinita, mecanismul va accepta urmatoarele operatii:
- `INIT` : initializeaza lista / sterge toate elementele din lista
- `APPEND [value]` : adauga la finalul listei valoarea `value`
- `INSERT [value] [index]` : adauga pe pozitia `index` valoarea `value`.
Daca indexul este mai mare decat lungimea listei, se adauga la final.
- `REMOVE [value]` : elimina din lista prima valoarea intalnita.
Daca aceasta nu exista in lista, se va afisa mesajul `Nu exista.`
- `PRINT` : afiseaza continutul curent al listei
- `EXIT` : termina executia

Observatii:
- se pot folosi functiile built-in pentru liste
- pentru `REMOVE`, nu folositi `try-catch`, ci verificati existenta elementului inainte de apelul functiei
- daca nu este apelata comanda `INIT` inaintea unei operatii, programul va da o eroare generica - nu trebuie sa o prindeti / sa o rezolvati.
Ganditi-va la ce valoare se poate folosi pe post de **default value** in Python_.

Exemplu de executie:
```
INIT
APPEND 10
APPEND 5
APPEND 10
PRINT
[10, 5, 10]
REMOVE 5
PRINT
[10, 10]
REMOVE 25
Nu exista.
INIT
PRINT
[]
INSERT 7 0
INSERT 100 99
PRINT
[7, 100]
EXIT
```
"""

def prob5() -> None: # doar afisare
    lista = None
    while True: # bucla infinita pana la comanda EXIT
        comanda = input().strip().split() # elimina spatiile de la inceput si sfarsit si desparte cuvintele
        if not comanda:
            continue

        operatie = comanda[0].upper() # transform primul cuvant din comanda in majuscule deci vor functiona: append, aPPEND, Append etc

        if operatie == "EXIT":
            break

        elif operatie == "INIT":
            lista = [] # lista goala salvata in var lista

        elif operatie == "APPEND":
            value = int(comanda[1]) # iau al 2 lea cuv din comanda, convert int
            lista.append(value) # il lipsesc la finalul listei

        elif operatie == "INSERT":
            value = int(comanda[1])
            index = int(comanda[2])
            # daca index > decat lungimea listei inserez la final
            if index >= len(lista):
                lista.append(value)
            else:
                lista.insert(index, value)

        elif operatie == "REMOVE": # elimina prima aparitie a valorii
            value = int(comanda[1])
            if value in lista:
                lista.remove(value)
            else:
                print("Nu exista.")

        elif operatie == "PRINT":
            print(lista)

prob5()