def fibonacci (num):
    if(num <= 0):
        return 1 
    return (fibonacci(num-1)) + fibonacci(num -2)

for i in range(100):
    print(fibonacci(i),end=(" "))