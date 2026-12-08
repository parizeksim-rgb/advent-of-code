
with open(r"C:\python scripty\AOC\task 5\input.txt", "r") as file:
    tlacitka = file.read().split()

hodnoty = {"0"}

for _ in range(3):
    nove_hodnoty = set()

    for hodnota in hodnoty:
        for tlacitko in tlacitka:

            if "->" in tlacitko:
                a, b = tlacitko[1:-1].split("->")
                vysledek = hodnota.replace(a, b)

            elif tlacitko == "[bksp]":
                vysledek = hodnota[:-1] if len(hodnota) > 1 else "0"

            elif tlacitko == "[oct]":
                vysledek = str(oct(int(hodnota))[2:])

            elif tlacitko.startswith("[*"):
                a = int(tlacitko[2:-1])
                vysledek = str(int(hodnota) * a)

            elif tlacitko.startswith("[/"):
                a = int(tlacitko[2:-1])
                vysledek = str(int(hodnota) // a)

            else:
                a = tlacitko[1:-1]
                vysledek = hodnota + a if hodnota != "0" else a

            nove_hodnoty.add(vysledek)

    hodnoty = nove_hodnoty

print("Počet různých hodnot:", len(hodnoty))
print(sorted(hodnoty, key=int))
print(sum(int(hodnota) for hodnota in hodnoty))
