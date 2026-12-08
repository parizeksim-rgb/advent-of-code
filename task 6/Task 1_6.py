graf = {}

# Načtení souboru
with open(r"C:\python scripty\AOC\task 6\input.txt", "r") as soubor:
    for radek in soubor:
        if "-" not in radek:
            continue

        cislo, sousede = radek.strip().split("-")
        cislo = int(cislo)

        if cislo not in graf:
            graf[cislo] = []

        for soused in sousede.split(","):
            soused = int(soused)

            graf[cislo].append(soused)

            if soused not in graf:
                graf[soused] = []

            graf[soused].append(cislo)

print(graf)

# Výpočet největší vzdálenosti pomocí BFS
def vzdalenost_od_vsech(start):
    fronta = [(start, 0)]
    navstiveno = [start]
    index = 0
    nejvetsi = 0

    while index < len(fronta):
        aktualni, vzdalenost = fronta[index]
        index += 1

        if vzdalenost > nejvetsi:
            nejvetsi = vzdalenost

        for soused in graf[aktualni]:
            if soused not in navstiveno:
                navstiveno.append(soused)
                fronta.append((soused, vzdalenost + 1))

    return nejvetsi


# Hledání středu
nejlepsi_cislo = None
nejlepsi_vzdalenost = float("inf")

for cislo in graf:
    vzdalenost = vzdalenost_od_vsech(cislo)

    if vzdalenost < nejlepsi_vzdalenost:
        nejlepsi_vzdalenost = vzdalenost
        nejlepsi_cislo = cislo

print(nejlepsi_cislo)
print(nejlepsi_vzdalenost)