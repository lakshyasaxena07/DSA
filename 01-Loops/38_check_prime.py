"""Ek number prime hai ya nahi check karo using loop"""

import math


n = 15
is_prime = True
limit=int(math.sqrt(n))+1

for i in range(2, limit):
    if n % i == 0:
        print(i)
        is_prime=False
    
print(is_prime)
