"""N tak ke saare Fibonacci numbers print karo.
0, 1, 1, 2, 3, 5, 8, 13, 21, 34, …
"""

# n = int(input("Enter range : "))
n=5
a, b = 0, 1

for i in range(n):
    print(a)
    temp = a + b
    a = b
    b = temp
