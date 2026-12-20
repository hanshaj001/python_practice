class Greetings:
    def __init__(self,name):
        self.name = name 

    def say_hello(self):
        print(f"Hello {self.name}")

greet1 = Greetings("Jane")
greet2 = Greetings("John")

greet1.say_hello()
greet2.say_hello()