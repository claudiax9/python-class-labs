import sys

def proceseaza_catalog(cale_intrare, cale_iesire):
    studenti = []

    try:
        with open(cale_intrare, 'r') as f:
            for linie in f:
                linie = linie.strip()
                if not linie: continue

                try:
                    nume, nota = linie.split(':')
                    nota = float(nota.strip())
                    if nota >= 4:
                        studenti.append((nume.strip(), nota))
                except ValueError:
                    print(f"format invalid pe linia: {linie}")

        studenti.sort(key=lambda x: x[1], reverse=True)

        with open(cale_iesire, 'w') as f:
            for nume, nota in studenti:
                f.write(f"{nume}: {nota}\n")

    except FileNotFoundError:
        print("eroare: fisierul de intrare nu exista.")


if __name__ == "__main__":
    if len(sys.argv) == 3:
        proceseaza_catalog(sys.argv[1], sys.argv[2])