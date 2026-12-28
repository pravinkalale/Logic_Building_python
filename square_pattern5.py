"""Problem Statement: To Print Solid Square Pattern AAAAA
BBBBB
CCCCC
DDDDD"""

for i in range(4):
    for j in range(5):
        print(chr(65 + i), end="")
    print()