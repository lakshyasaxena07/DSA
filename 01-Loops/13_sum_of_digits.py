'''Digits ka sum nikalo (e.g. 1234 → 10) while loop se. '''

n=int(input("Enter Number : "))
res=0

while n>0:
    rem=n%10
    res+=rem

    n=int(n/10)

print("Sum : ",res)