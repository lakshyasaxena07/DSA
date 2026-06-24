"""User se number lo aur while loop se uska reverse print karo (digits ek
ek karke)."""

n = int(input())

while n > 0:
    print(n % 10, end="")
    n = int(n / 10)
