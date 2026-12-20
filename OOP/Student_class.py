class Student:
    def __init__(self,name , roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
    def total(self):
        return sum(self.marks)

    def percentage(self):
        full_marks = len(self.marks)*100
        return self.total()/full_marks * 100

s1 = Student("John",1,[90,80,90,50])
print(s1.name, s1.total(), s1.percentage())\


# lintewrs , why not arg





def Marks(marks):
    