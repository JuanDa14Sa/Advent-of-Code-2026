import os
from collections import Counter

with open("input.txt", 'r') as input:
    data = input.read()
    lines = [l for l in data.split('\n')]
    
n = len(lines)
counter_data = Counter(lines).most_common()[:-n-1:-1]
print(counter_data)

most_common1 = counter_data[0]
most_common2 = counter_data[1]
most_common3 = counter_data[2]

print(most_common1)
print(int(most_common1[0]))
result = int(most_common1[0])*int(most_common2[0])*int(most_common3[0])
print(result)