with open(r"C:\python scripty\AOC\task 2\input.txt", "r") as file:
    data = file.read().strip()

print(data)


sequence = "roygbv"

current = 0  
result = []

for letter in data:
    target = sequence.index(letter)

    distance = (target - current) % len(sequence)
    if distance == 0:
        distance = len(sequence)

    result.append(distance)
    current = target

print(result)

result_sum = sum(result)
print("Výsledek:", result_sum)

sort_order = "rvbgyo"
data2 = sorted(data, key=sort_order.index)
print (data2)

current = 0  
result2 = []

for letter in data2:
    target = sequence.index(letter)

    distance = (target - current) % len(sequence)
    if distance == 0:
        distance = len(sequence)

    result2.append(distance)
    current = target

print(result2)
result_sum2 = sum(result2)
print("Výsledek:", result_sum2)

pokus = len(data) * len(sequence) - (len(set(data))-1) - (len(sequence)-len(set(data))) 
print("Pokus:", pokus)
