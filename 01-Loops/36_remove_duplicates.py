"""List mein se saare duplicate elements remove karo, order maintain
karo."""

l = [2, 3, 4, 2, 2, 3, 1, 1, 1, 9, 9]
seen = set()
res = []
for i in l:
    if i not in seen:
        res.append(i)
        seen.add(i)

# res=[res.append(i) for i in l elseif i not in res else continue]

print(l)
print(res)
