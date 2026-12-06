for user_number in  range(1,100):
    if(user_number%3 == 0 and user_number%5 == 0):
        print("FizzBuzz")
    elif(user_number%3):
        print("Fizz")
    elif(user_number % 5):
        print("Buzz")
    else:
        print('Not divisible number ',user_number)