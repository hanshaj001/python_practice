subject_1 = float(input("Enter marks of subject 1 :" ))
subject_2 = float(input("Enter marks of subject 2 : "))
subject_3 = float(input("Enter marks of subject 3 : "))

total_marks = subject_1+ subject_2 + subject_3
percentage_ = (total_marks/300)*100

if percentage_>80:
    print("Distinction")
elif (percentage_ >=60 and percentage_ <80) :
    print("first Division")
elif (percentage_ >=50 and percentage_ <60) :
    print("second Division")
elif (percentage_ >=40 and percentage_ <50) :
    print("third Division")
else:
    print("You $#* Fail")