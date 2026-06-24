'''Ek string mein kitne vowels hain count karo.'''

str="Lakshya saxena"
vowal="AEIOUaeiou"
count=0

for ch in str:
    if ch in vowal:
        count+=1

print(f"Count : {count}")