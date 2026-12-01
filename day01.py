from aoc import AocData
from collections import defaultdict

data = AocData(1)

counts = defaultdict(lambda: 0)

for l in data.lines():
    counts[int(l)] += 1

top3 = sorted(counts.items(), key=lambda n: n[1], reverse=True)        

print(top3[0][0] * top3[1][0] * top3[2][0])
print(top3[-1][0] * top3[-2][0] * top3[-3][0])