"""Problem Statement: To Print Solid Square Pattern 1111
0000
1111
0000"""


for i in range(4):
    for j in range(4):
        if i % 2 == 0:
            print(1, end="")
        else:
            print(0, end="")
    print()