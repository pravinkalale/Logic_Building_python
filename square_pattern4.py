"""Problem Statement: To Print Solid Square Pattern @*@
@*@
@*@"""

for i in range(3):
    for j in range(3):
        if j % 2 == 0:
            print("@", end="")
        else:
            print("*", end="")
    print()