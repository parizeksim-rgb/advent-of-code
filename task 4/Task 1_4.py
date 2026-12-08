with open(r"C:\python scripty\AOC\task 4\input.txt", "r") as file:
    data = file.read().strip()

data2 = "".join(data.splitlines())

soucet = 0

for radek in data.splitlines():
    n = len(radek)

    for delka in range(1, n + 1):
        znaky = [None] * delka
        platny = True

        for i, znak in enumerate(radek):
            if znak == "?":
                continue

            pozice = i % delka

            if znaky[pozice] is None:
                znaky[pozice] = znak
            elif znaky[pozice] != znak:
                platny = False
                break

        if platny:
            soucet += delka
            break

print("Součet jednotlivých řádků:", soucet)

soucet2 = 0
n = len(data2)

for delka in range(1, n + 1):
    znaky = [None] * delka
    platny = True

    for i, znak in enumerate(data2):
        if znak == "?":
            continue

        pozice = i % delka

        if znaky[pozice] is None:
            znaky[pozice] = znak
        elif znaky[pozice] != znak:
            platny = False
            break

    if platny:
        soucet2 = delka
        break

print("Délka vzoru pro celý soubor:", soucet2)