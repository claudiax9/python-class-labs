"""
Problema 3 — Clasa "Factura"

Se cere să se implementeze o clasă Factura care reține o listă de produse cumpărate.
Folositi clasa "Produs" implementata la problema 2 pentru a reprezenta produsele.

Clasa trebuie să aibă:

atribut:
    produse (listă de produse)

metode:
    adauga_produs(nume, pret, cantitate) — adaugă produsul în listă
    valoare_totala() — returnează suma tuturor produselor (pret * cantitate)
    cel_mai_scump() — returnează produsul cu cel mai mare preț unitar
    afisare() — afișează toate produsele, cu totalul final.
"""

class Produs:
    def __init__(self, nume, pret, cantitate):
        self.nume = nume
        self.pret = pret
        self.cantitate = cantitate
    def valoare_totala(self):
        return self.pret * self.cantitate
    def actualizeaza_cantitate(self, noua_cantitate):
        self.cantitate += noua_cantitate
        print(f"Noua cantitate: {self.cantitate}")
    def descriere(self):
        valoare = self.valoare_totala()
        print(f"Produs: {self.nume}, Preț: {self.pret} lei, Cantitate: {self.cantitate}, Valoare totală: {valoare} lei")


class Factura:
    def __init__(self):
        self.produse = []
    def adauga_produs(self, nume, pret, cantitate):
        self.produse.append(Produs(nume, pret, cantitate))
    def valoare_totala(self):
        suma_total = sum(p.valoare_totala() for p in self.produse)
        return suma_total
    def cel_mai_scump(self):
        produs_scump = max(self.produse, key=lambda p: p.pret)
        print(f"Produsul cel mai scump: {produs_scump.nume}")
    def afisare(self):
        for p in self.produse:
            p.descriere()
            valoare_finala_totala = self.valoare_totala()
        print(f"Valoare totala: {valoare_finala_totala}")


f1 = Factura()
f1.adauga_produs("mere", 5, 10)
f1.adauga_produs("pere", 4, 15)
f1.cel_mai_scump()
f1.afisare()