#Print 1 to 10 Fibonacci Series.

def fibonacci(n):
    a=0
    b=1
    
    for i in range(n):
        print(a)
        c = a+b
        b = a
        a = c
        
fibonacci(10)