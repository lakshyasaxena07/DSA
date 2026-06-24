'''Multiplication table 1 se 5 tak (5x5 grid) print karo.'''

num=5

for i in range(1,num+1):
    for j in range(i,i*num+1,i):
        print(f"{j} ",end="")
    print()