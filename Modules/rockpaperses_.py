import random
user_input = input('Chose Rock paper scissors : ')
game_list = ('rock','paper','scissors')


# computer_random_value = random.random(game_list)

computer_random_value = random.choice(game_list)

if(user_input == computer_random_value):
    print("Computer choise: ",computer_random_value)
    print("tie")
elif(user_input == 'rok' and computer_random_value == 'paper'):
    print("Computer choise: ",computer_random_value)
    print("Computer Win ")
elif(user_input == 'rok' and computer_random_value == 'scissors'):
    print("Computer choise: ",computer_random_value)
    print("USer Win ")
elif(user_input == 'scissors' and computer_random_value == 'rock'):
    print("Computer choise: ",computer_random_value)
    print("Computer Win")
elif(user_input == 'scissors' and computer_random_value == 'paper'):
    print("Computer choise: ",computer_random_value)
    print("User Win")
else:
    print("You entered Something wrong:::::")
   
