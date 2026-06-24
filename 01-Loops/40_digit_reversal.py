"""Ek number ka digit reversal karo using loop (e.g. 1234 → 4321)."""

n = 1234

while n > 0:
    print(n % 10,end='')
    n//=10
