#Check whether the given character is uppercase or lowercase

p = input("Enter a character:")

if p.isupper():
    print("Given character in uppercase")
elif p.islower():
    print("Given character in lowercase")
else:
    print("Niether uppercase nor lowercase")
