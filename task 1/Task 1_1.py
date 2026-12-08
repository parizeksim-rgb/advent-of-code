

with open(r"C:\python scripty\AOC\task 1\input.txt", "r") as file:
    numbers = [int(line.strip()) for line in file if line.strip()]

print(numbers[1])
print(len(numbers))

count = {}
for number in numbers:
    count[number] = count.get(number, 0) + 1

sorted_count = sorted(count.items(), key=lambda x: x[1], reverse=True)
print(sorted_count[:3])

print([number for number, count in sorted_count[:3]])

vysledek = 1
for number in [number for number, count in sorted_count[:3]]:
    vysledek *= number
print("Výsledek:", vysledek)

sorted_count2 = sorted(count.items(), key=lambda x: x[1], reverse=False)
print(sorted_count2[:3])

vysledek2 = 1
for number in [number for number, count in sorted_count2[:3]]:
    vysledek2 *= number
print("Výsledek2:", vysledek2)