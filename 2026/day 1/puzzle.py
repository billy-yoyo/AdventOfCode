from collections import Counter

with open("data") as f:
    ns = Counter([int(x) for x in f if x.strip()])

best = sorted(ns.items(), key=lambda x: x[1])[:3]

x = 1
for n, _ in best:
    x *= n
print(x)
