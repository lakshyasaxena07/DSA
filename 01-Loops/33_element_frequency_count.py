'''List mein ek given element kitni baar aata hai count karo.'''

l=[2,3,4,2,2,3,1,1,1,9,9]

freq={}

for i in l:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1

print(f"Frequency : {freq}")