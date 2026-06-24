"""List mein second largest element dhundo bina sort kiye."""

arr = [1, 20, 3, 40, 5, 6, 75, 8, 9, 10]

largest = 0
sec_largest = 0

for i in arr:
    if i > sec_largest and i!=largest:
        sec_largest = i

for i in arr:   
    if i > largest:
        largest = i
    

print(largest)
print(sec_largest)