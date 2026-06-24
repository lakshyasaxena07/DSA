"""List ka maximum aur minimum element loop se dhundo (max()/min()
mat use karo)."""

l = [25, 36, 12,0,-69, 85, 69]
maxx = l[0]
minn = l[0]

for i in range(len(l)):
    # print(f"l[{i}] : {l[i]}")
    if l[i] > maxx:
        maxx = l[i]
    elif l[i] < minn:
        minn = l[i]

print(f"max : {maxx}")
print(f"min : {minn}")