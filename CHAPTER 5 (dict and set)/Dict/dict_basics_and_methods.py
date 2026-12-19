# ==============================================================================
# Dictionary Basics, Essential Methods, and Comprehensions
# Topic: Core Python Dictionary Learning Guide
# ==============================================================================
# A dictionary stores data in key-value pairs: {key: value}.
# - Keys must be unique and immutable (e.g., strings, numbers, tuples).
# - Values can be any data type (numbers, strings, lists, other dicts, etc.).
# - Dictionaries maintain insertion order (Python 3.7+).

# ------------------------------------------------------------------------------
# 1. Creating a Dictionary and Accessing Values Safely
# ------------------------------------------------------------------------------
student = {
    "name": "Aarav",
    "age": 20,
    "course": "Computer Science",
    "semester": 3,
}

# Direct lookup using square brackets (raises KeyError if key does not exist)
print("Student Name:", student["name"])

# Safe lookup using .get(key, default_value) avoids crashing on missing keys
print("Phone (safe lookup):", student.get("phone", "Not provided"))

# ------------------------------------------------------------------------------
# 2. Adding, Updating, and Deleting Entries
# ------------------------------------------------------------------------------
# Adding a new key-value pair
student["email"] = "aarav@example.com"

# Updating an existing value
student["semester"] = 4

# Updating multiple keys at once using .update()
student.update({"age": 21, "city": "Kathmandu"})

# Removing a key and getting its value using .pop()
removed_course = student.pop("course")
print("Removed course:", removed_course)

# .setdefault(key, default) inserts the key ONLY if it is not already present
student.setdefault("grade", "A")
student.setdefault("name", "Ignored Name")  # Keeps "Aarav" since "name" exists

print("Updated student dict:", student)

# ------------------------------------------------------------------------------
# 3. Looping Through Keys, Values, and Items
# ------------------------------------------------------------------------------
print("\n--- Student Profile ---")
# .items() lets you unpack both key and value in each iteration
for key, value in student.items():
    print(f"  {key.capitalize()}: {value}")

# You can also inspect keys and values separately
print("All keys:", list(student.keys()))
print("All values:", list(student.values()))

# Checking membership (checks keys by default, very fast O(1) lookup)
print("Has email?", "email" in student)

# ------------------------------------------------------------------------------
# 4. Merging Two Dictionaries (Python 3.9+ '|' operator)
# ------------------------------------------------------------------------------
default_settings = {"theme": "light", "font_size": 14, "autosave": True}
user_settings = {"theme": "dark", "font_size": 16}

# Values from the right-hand dictionary override matching keys from the left
final_settings = default_settings | user_settings
print("\nMerged settings:", final_settings)

# ------------------------------------------------------------------------------
# 5. Dictionary Comprehension (Concise Dict Creation & Filtering)
# ------------------------------------------------------------------------------
# Build a dictionary of numbers and their squares
squares = {num: num ** 2 for num in range(1, 6)}
print("\nSquares:", squares)

# Filter an existing dictionary to keep only passing scores (>= 50)
exam_scores = {"Math": 85, "Physics": 42, "Python": 94, "History": 48, "English": 76}
passed_subjects = {
    subject: score for subject, score in exam_scores.items() if score >= 50
}
print("Passed subjects:", passed_subjects)

# Swap keys and values (useful when all values are unique)
country_codes = {"NP": "Nepal", "IN": "India", "JP": "Japan"}
code_by_country = {country: code for code, country in country_codes.items()}
print("Reversed lookup:", code_by_country)
