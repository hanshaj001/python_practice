user_input = input("enter a text")

vowel = 0
for s in user_input:
    if(s.lower() in['a','e','i','o','u'] ):
        vowel+=1
print(vowel)