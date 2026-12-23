class Student:
    def __init__(self,name):
        self.name = name 
    def __str__(self):
        return f"student_name = {self.name}"
    def say_hello(self):
        return f"Good Morning {self.name}"

s1 = Student('Hansh')
print(s1)

