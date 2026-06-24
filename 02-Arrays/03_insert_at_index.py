'''List mein ek element insert karo specific index pe.'''


arr = list(range(1,11))
    
print(arr)

index=int(input("index : "))
value=int(input("value : "))

arr.insert(index,value)

print(arr)
