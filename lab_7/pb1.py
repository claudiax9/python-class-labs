def filtreaza_cuvinte(text, litera):
    cuvinte = text.split()
    rezultat = [cuv for cuv in cuvinte if litera.lower() in cuv.lower()] #
    return rezultat

print(filtreaza_cuvinte("programarea in python este utila", "p"))