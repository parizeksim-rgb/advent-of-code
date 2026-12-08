import pandas as pd

with open(r"C:\python scripty\AOC\task 3\input.txt", "r") as file:
    grid = [list(line.strip()) for line in file]

print(type(grid))

squares = 0

height = len(grid)
width = len(grid[0])
print(f"Height: {height}, Width: {width}")


for y in range(height):
    for x in range(width):

        if grid[y][x] == '#':
            for d in range(1, min(height - y, width - x)):

                if (grid[y][x + d] == '#' and
                    grid[y + d][x] == '#' and
                    grid[y + d][x + d] == '#'):

                    squares += 1

print("Počet čtverců:", squares)


squares2 = 0

for y1 in range(height):
    for x1 in range(width):

        if grid[y1][x1] != '#':
            continue

        for y2 in range(y1, height):
            for x2 in range(x1 + 1, width):

                if grid[y2][x2] != '#':
                    continue

                # Vektor 
                dx = x2 - x1
                dy = y2 - y1

                # Otočení o 90 stupňů
                px = -dy
                py = dx

                # dopočítání rohů
                x3 = x2 + px
                y3 = y2 + py

                x4 = x1 + px
                y4 = y1 + py

                # Kontrola hranic gridu
                if not (0 <= x3 < width and 0 <= y3 < height):
                    continue

                if not (0 <= x4 < width and 0 <= y4 < height):
                    continue

                # Kontrola zbývajících rohů
                if grid[y3][x3] == '#' and grid[y4][x4] == '#':
                    squares2 += 1

print("Počet čtverců:", squares2)