'''User se guess lo (1-10). Jab tak sahi guess na kare tab tak loop 
chale.'''

target= 6
guess=None
while guess != target :
    guess=int(input("Guess the predefined number : "))

print("🎉 Correct guess!")
