"""Problem Statement: To Print Hollow Square Pattern
1111
0 0
1 1
0000"""

n = 4

for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1:
            print(1 if i == 0 else 0, end="")
        elif j == 0 or j == n-1:
            print(0 if i == 1 else 1, end=" ")
        else:
            print(" ", end="")
    print()