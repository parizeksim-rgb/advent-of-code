
import re

# ==========================================
# NASTAVENÍ
# ==========================================

CILE = "SHOVEL"

# ==========================================
# NAČTENÍ VSTUPNÍHO SOUBORU
# ==========================================

with open(r"C:\python scripty\AOC\task 7\input.txt", "r") as soubor:
    radky = soubor.readlines()

# ==========================================
# ZPRACOVÁNÍ VZTAHŮ
# ==========================================

body = {}
vztahy = []

for cislo_radku, radek in enumerate(radky, start=1):
    radek = radek.strip()

    if not radek:
        continue

    # Absolutní souřadnice
    shoda = re.fullmatch(
        r"(\w+) is at (-?\d+),(-?\d+)",
        radek
    )

    if shoda:
        jmeno, x, y = shoda.groups()
        body[jmeno] = (float(x), float(y))
        continue

    # Relativní posun
    shoda = re.fullmatch(
        r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)",
        radek
    )

    if shoda:
        jmeno, dx, dy, jiny = shoda.groups()

        vztahy.append((
            "posun", jmeno, jiny,
            float(dx), float(dy), cislo_radku
        ))
        continue

    # Bod uprostřed mezi dvěma body
    shoda = re.fullmatch(
        r"(\w+) is between (\w+) and (\w+)",
        radek
    )

    if shoda:
        jmeno, prvni, druhy = shoda.groups()

        vztahy.append((
            "stred", jmeno, prvni, druhy, cislo_radku
        ))
        continue

# ==========================================
# UKLÁDÁNÍ SOUŘADNIC
# ==========================================

def uloz(jmeno, x, y):

    if jmeno in body:
        stare_x, stare_y = body[jmeno]

        if abs(stare_x - x) > 0.001 or abs(stare_y - y) > 0.001:
            raise ValueError(
                f"Rozpor v souřadnicích bodu {jmeno}: "
                f"{body[jmeno]} versus ({x}, {y})"
            )

        return False

    body[jmeno] = (x, y)
    return True

# ==========================================
# VÝPOČET SOUŘADNIC
# ==========================================

zmena = True
pocet_pruchodu = 0

while zmena:

    zmena = False
    pocet_pruchodu += 1

    for vztah in vztahy:

        typ = vztah[0]

        # --------------------------------------
        # RELATIVNÍ POSUN
        # --------------------------------------

        if typ == "posun":

            _, a, b, dx, dy, cislo = vztah

            # Známe výchozí bod B
            if b in body:

                bx, by = body[b]

                if uloz(a, bx + dx, by + dy):
                    zmena = True

            # Známe cílový bod A
            if a in body:

                ax, ay = body[a]

                if uloz(b, ax - dx, ay - dy):
                    zmena = True

        # --------------------------------------
        # BOD UPROSTŘED
        # --------------------------------------

        elif typ == "stred":

            _, a, b, c, cislo = vztah

            # Známe oba krajní body
            if b in body and c in body:

                bx, by = body[b]
                cx, cy = body[c]

                if uloz(a, (bx + cx) / 2, (by + cy) / 2):
                    zmena = True

            # Známe střed a první krajní bod
            elif a in body and b in body:

                ax, ay = body[a]
                bx, by = body[b]

                if uloz(c, 2 * ax - bx, 2 * ay - by):
                    zmena = True

            # Známe střed a druhý krajní bod
            elif a in body and c in body:

                ax, ay = body[a]
                cx, cy = body[c]

                if uloz(b, 2 * ax - cx, 2 * ay - cy):
                    zmena = True

# ==========================================
# VÝPIS VÝSLEDKU
# ==========================================

print()
print("=" * 45)
print("VÝSLEDEK VÝPOČTU")
print("=" * 45)

print(f"Počet průchodů: {pocet_pruchodu}")
print(f"Počet vypočítaných bodů: {len(body)}")
print()

if CILE in body:

    x, y = body[CILE]

    print(f"Souřadnice bodu {CILE}:")
    print(f"X = {x:g}")
    print(f"Y = {y:g}")

else:

    print(f"Bod {CILE} se nepodařilo dopočítat.")

    print()
    print("Některé nevyřešené body:")

    vsechny_body = set()

    for vztah in vztahy:

        if vztah[0] == "posun":
            _, a, b, dx, dy, cislo = vztah
            vsechny_body.update([a, b])

        else:
            _, a, b, c, cislo = vztah
            vsechny_body.update([a, b, c])

    for jmeno in sorted(vsechny_body - body.keys()):
        print(jmeno)

print()
print("Výpočet dokončen.")
