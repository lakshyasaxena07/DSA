'''Right-angled star pattern print karo (5 rows): * ** *** **** ***** '''

row=5

for i in range(row):
    for j in range(i+1):
        print(" * ",end="")
    print()