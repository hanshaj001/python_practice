no_of_students = int(input("enter the niumber of students :"))
marks_list = list()

# with open("abc.txt", "a") as file:

for i in range(no_of_students):
    name = input("Enter your name: ")
    maths = int(input("enter the niumber of maths :"))
    english = int(input("enter the niumber of english :"))

    science = int(input("enter the niumber of science :"))
    
    details = [name,maths,english,science]
    marks_list.append(details)

for item in marks_list:
    total = sum(item[1:])
    print(total)





