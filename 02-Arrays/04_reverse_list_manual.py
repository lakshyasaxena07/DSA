'''List ko reverse karo bina reverse() use kiye. '''


arr = list(range(1,11))
    
print(arr)

rev=[]
for i in range(len(arr)-1,-1,-1):
    rev.append(arr[i])

print(rev)