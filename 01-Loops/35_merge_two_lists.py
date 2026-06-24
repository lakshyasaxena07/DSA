"""Do lists merge karo bina zip() ya + use kiye — loop se."""

l1 = [1, 2, 3, 4, 5]
l2 = [25, 36, 12, 0, 59, 85, 69]
res= []

# for i in l1:
#     res.append(i)

# for j in l2:
#     res.append(j)
[res.append(i) for i in l1]
[res.append(j) for j in l2]

# [res.append(i) for i in range(10) if i%2==0]


print(res)