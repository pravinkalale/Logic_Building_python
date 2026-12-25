#Print the sum of digits of numbers 5874979

num = 5874979
sum = 0

while num > 0:
    rem = num % 10
    sum = sum + rem
    num = num // 10
    
print(sum)


#Using for loop

num = 5874979
sum = 0

for digits in str(num):
    sum = sum + int(digits)
    
print(sum)


    
    