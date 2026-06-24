'''List ke saare elements ka average nikalo.'''

l = [25, 36, 12,0,-69, 85, 69]
total=0

for i in range(len(l)):
    total+=l[i]

avg=total/len(l)

print(f"average : {avg}")