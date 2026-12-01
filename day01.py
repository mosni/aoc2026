from collections import defaultdict
from math import prod

from aoc import AocData


data = AocData(1)

counts = defaultdict(int)

for l in data.lines():
    counts[int(l)] += 1

top = sorted(counts.items(), key=lambda n: n[1], reverse=True)        

print(prod([value for value, _ in top][:3]))
print(prod([value for value, _ in top][-3:]))