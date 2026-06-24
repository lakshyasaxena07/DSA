'''User se numbers lo tab tak jab tak 0 na enter kare, sum print karo at 
the end. '''

sum=0
num=None
while num!=0:
    num=int(input("Enter number : "))
    sum+=num

print(f"sum of all numbers is : {sum}")