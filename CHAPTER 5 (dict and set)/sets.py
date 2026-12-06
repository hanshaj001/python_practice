# # fruits_set={'apple','mango','grapes','apples'}
# # E_Set = {}
# # print(type(E_Set))
# # print(fruits_set)

# a = {1,2,3,4,5}
# b={2,4,5,6}
# a.update(b)

# print(a)

# # a.remove(10)
# a.discard(10)
# print(a)

# print(a.intersection(b))
# print(a.union(b))


# c= frozenset(a)
# print(c)

# c.add(20)

# print(6 & 3)




# (A.difference_update(B))
# print(A)


# A = {1, 2, 3, 4, 5,5}
# B = {1,2,3, 4, 5}

# print(A==B)

# fruits = {'mango','banana','grapes','orange'}

# for fruit in fruits :
#     print(fruit)

# list_fruit = list(fruits)
# print(list_fruit[0])

# A = {1, 2, 3, 4, 5,5}

# evenNum = []

# print(type(evenNum))
# # for a in A :
# #     if(a%2==0):
# #        evenNum.add(a)

# # print(evenNum)


# A = {1, 2, 3, 4, 5,5}

# squeqre = {num**2 for num in A}
# print(squeqre)

emails = [
    "a@gmail.com",
    "b@gmail.com",
    "a@gmail.com",
    "c@gmail.com"
]

print(set(emails))

# who attend both clases


# python_students = {"Ram", "Hari", "Sita", "Gita"}

# java_students = {"Hari", "Sita", "Mohan"}

# print(python_students.intersection(java_students))

# # Example 3: Find users who haven't purchased anything
# registered = {"Ram", "Hari", "Sita", "Gita"}

# purchased = {"Hari", "Gita"}
# print(registered-purchased)

sentence = "python is easy and python is powerful"
words = sentence.split()
print(words)
print(len(set(words)))
print(len(words))

import this