class Zoo:
    def __init__(self, lista_animale):
        # set asigura ca nu exista duplicate
        self.animale = set(lista_animale)

    def statistics(self):
        # afisare numar total si lista alfabetica
        lista_sortata = sorted(list(self.animale))
        print(f"total animale: {len(self.animale)}")
        print(f"lista: {', '.join(lista_sortata)}")

    def update(self, lista_noua):
        # actualizeaza setul cu animale noi
        self.animale.update(lista_noua)

    def __str__(self):
        # afisare animale separate prin spatiu la apelul print()
        return " ".join(self.animale)

gradina = Zoo(["lion", "tiger", "elephant", "lion"])
gradina.update(["monkey", "tiger"])
gradina.statistics()
print(gradina)