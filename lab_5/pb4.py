"""
Problema 4 — Clasa "JocCuZaruri"

Simulează un joc de noroc cu mai mulți jucători, fiecare aruncând zarul. Jocul va avea mai multe runde (date de la tastatura).

Creează o clasă "JocCuZaruri" cu:

atribute:
    jucatori — listă cu numele jucătorilor
    scoruri — dicționar {nume: scor total}
    runde — numarul de runde

metode:
    runda() — fiecare jucător aruncă zarul o dată (valoare între 1–6 -> random.randint(1, 6))
    afisare_scoruri() — afișează scorurile actuale
    castigator() — returnează jucătorul cu scorul cel mai mare, daca sunt mai multi cu acelasi scor, acestia vor arunca din nou zarul si castigatorul va fi cel cu zarul mai mare.
"""
import random

class JocCuZaruri:
    def __init__(self, jucatori, runde):
        self.jucatori = jucatori
        self.scoruri = {j: 0 for j in jucatori} # dictionar, scorurile initiale sunt 0
        self.runde = runde

    def runda(self):
        print("Rundă curentă")

        for j in self.jucatori:
            valoare_zar = random.randint(1, 6)
            self.scoruri[j] += valoare_zar
            print(f"Zarul aruncat de {j} are valoarea {valoare_zar}. Scor total: {self.scoruri[j]}")

    def afisare_scoruri(self):
        print("Panou de scor")
        for j, p in self.scoruri.items():
            print(f"Jucătorul {j}: {p} puncte")

    def castigator(self):
        scor_maxim = max(self.scoruri.values())
        jucatori_cu_scor_maxim = [j for j, s in self.scoruri.items() if s == scor_maxim]
        if len(jucatori_cu_scor_maxim) == 1:
            castigator = jucatori_cu_scor_maxim[0]
            print(f"Castigatorul este {castigator}")
        else:
            print("Egalitate! Aruncare noua!")
            arunca_zar_nou = {j: random.randint(1, 6) for j in jucatori_cu_scor_maxim}
            for j, z in arunca_zar_nou.items():
                print(f"{j} a aruncat zarul {z}")
            scor_maxim_final =max(arunca_zar_nou.values())
            castigator = [j for j, z in arunca_zar_nou.items() if z == scor_maxim_final][0]
            print(f"Castigatorul este {castigator}")

jc = JocCuZaruri(4, 3)
jc.runda()