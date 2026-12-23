class Animal:
    def __init__(self,name):
        self.name = name
    def sound (self,sound):
        return f"Sound:,{sound}"

class Dog(Animal):
    def __init__(self, name,breed):
        super().__init__(name)
        self.breed = breed
    def detail(self):
        print("Iam ", self.name,"My breed : ",self.breed)


class Cat(Animal):
    def sound(self, sound):
        return super().sound(sound)



dog = Dog("dog","Pug")
dog.detail()