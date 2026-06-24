'''Number pattern print karo: 
1 
1 2 
1 2 3
1 2 3 4 '''

n=4

for i in range(n+1):
    for j in range(1,i+1):
        print(f" {j} ",end="")
    print()