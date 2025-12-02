import csv
import numpy as np

#file = open("inputs/input_01.txt", "r")

with open("inputs/input_02.txt") as f:
    for line in f.readlines():
        splitted = line.split(",")

invalid = []
for range in splitted:
    a_to_b = range.split("-")
    a, b = a_to_b[0], a_to_b[1]
    
    r = np.arange(int(a), int(b) + 1).tolist()
    for val in r:
        s_val = str(val)
        s_mid = int(len(s_val)/2)
        if len(s_val) % 2 != 0:
            continue

        s_i = s_val[0:s_mid]
        s_j = s_val[s_mid:len(s_val)]
        if s_i == s_j:
            invalid.append(val)


print(sum(invalid))
    

