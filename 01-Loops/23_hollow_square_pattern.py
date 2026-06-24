'''Hollow square pattern print karo (N=5): sirf border mein * baaki 
spaces.'''

from cv2 import DrawMatchesFlags_DRAW_RICH_KEYPOINTS


n=5

for i in range(1,n+1):
    for j in range(1,n+1):

        if (i==1 or i==n or j==1 or j==n):
            print("* ",end="")
        else:
            print("  ",end="")
    
    print()
    
