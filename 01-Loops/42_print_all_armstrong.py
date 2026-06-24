"""1 se 500 tak ke saare Armstrong numbers print karo."""


def check_armstrong(n):
    cpy = n
    count = len(str(n))
    total = 0

    while n != 0:
        rem = n % 10
        total += pow(rem, count)
        n //= 10

    if total == cpy:
        print(cpy)


for i in range(1, 501):
    check_armstrong(i)
