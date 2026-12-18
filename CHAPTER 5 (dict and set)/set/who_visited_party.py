# 1. Set — Find Common Friends
# Difficulty: Beginner to Intermediate

# You have two groups of students. Each group contains the names of students who attended a party.
# group1 = {"Ram", "Sita", "Hari", "Gita"}group2 = {"Sita", "Hari", "Ravi", "Nabin"}


# Your task:

# Write a Python program that:
# 1. Finds the students who attended both parties.
# 2. Finds the students who attended only the first party.
# 3. Finds all unique students who attended at least one party.
# 4. Adds "Anil" to group1 and displays the updated set.
# Expected results:
# - Both parties: {"Sita", "Hari"}
# - Only the first party: {"Ram", "Gita"}
# - All unique students: {"Ram", "Sita", "Hari", "Gita", "Ravi", "Nabin"}
# Hint: Explore set intersection (&), difference (-), union (|), and the add() method.

group1 = {"Ram", "Sita", "Hari", "Gita"}
group2 = {"Sita", "Hari", "Ravi", "Nabin"}

print("students who attended both parties:")
print(group1&group2)

print("the students who attended only the first party.")
print(group1-group2)

print("all unique students who attended at least one party.")
print(group1|group2)

print("")
print(group1.add("Anil"))
print(group1)
