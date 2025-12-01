import os

#file = open("inputs/input_01.txt", "r")
file = open("inputs/test.txt", "r")
input = [s.strip() for s in file.readlines()]

sum = 0
pos = 50
spins = 0
for line in input:
    dir = line[0]
    val = int(line[1:])
    step = 1 if dir == "R" else -1

    for _ in range(val):
        pos = (pos + step) % 100
        if pos == 0:
            spins += 1

    if pos == 0:
        sum += 1


print(sum)
print(spins)

