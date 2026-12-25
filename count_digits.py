#Count the digits of this number 768547 

num = 768547

count = 0

while num > 0:
    num = num // 10
    count += 1
    
print("Total digits=",count)

