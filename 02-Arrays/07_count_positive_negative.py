'''List mein kitne positive aur kitne negative numbers hain count karo.'''

arr=[-1,-65,-3,8,6,4,9]

neg=0
pos=0

for i in arr:
    if i<0:
        neg+=1
    else:
        pos+=1

print("Negative : ",neg,"Positive : ",pos)