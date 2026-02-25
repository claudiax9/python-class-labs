"""
Problema 2 — Clasa "Produs"

Creează o clasă Produs cu:

atribute:
    nume
    pret
    cantitate
metode:
    valoare_totala() → returnează pret * cantitate
    actualizeaza_cantitate(noua_cantitate)
    descriere() → afișează un mesaj de forma: "Produs: Mere, Preț: 3.5 lei, Cantitate: 10, Valoare totala: 35 lei"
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
    def descrire(self):
        print(f"Produs: {self.nume}, Preț: {self.pret} lei, Cantitate: {self.cantitate}, Valoare totală: {self.valoare_totala()} lei")


produs = Produs("mere", 3.5, 10)
produs.valoare_totala()
produs.descrire()
produs.actualizeaza_cantitate(35)
produs.descrire()