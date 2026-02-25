"""
Problema 1 — Clasa "ContBancar"

Creează o clasă ContBancar cu:

atribute:
    titular
    sold
metode:
    depunere(suma)
    retrage(suma)
    afiseaza_sold()

Dacă se încearcă retragerea unei sume mai mari decât soldul, afișează un mesaj de eroare.
"""

class ContBancar:
    # __init__ - constructor
    def __init__(self, titular, sold=0):
        self.titular = titular
        self.sold = sold
    def depunere(self, suma):
        self.sold += suma
        print(f"s-a depus suma de {suma} euro")
    def retragere(self, suma):
        if self.sold < suma:
            print("fonduri insuficiente pentru retragere")
        else:
            self.sold -= suma
            print(f"s-a retras suma de {suma} euro")
    def afiseaza_sold(self):
        print(f"soldul curent: {self.sold} euro")


c11 = ContBancar("Claudia")
c11.depunere(100)
c11.retragere(110)
c11.afiseaza_sold()