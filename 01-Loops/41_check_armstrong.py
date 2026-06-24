"""Armstrong number check karo (e.g. 153 = 1³+5³+3³)."""


n = 947
cpy=n
count = len(str(n))
total = 0

while n != 0:
    rem = n % 10
    total += pow(rem, count)
    n//=10


if total==cpy:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
