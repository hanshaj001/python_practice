# name = "Hansh"

# print(name) 

# # endswith function applicable in String
# print(name.endswith("h")) # True
# print(name.endswith("ha")) # False

# #startswith
# print(name.startswith("h")) # caseSensitive
# print(name.startswith("H")) # caseSensitive


# #Concatinate
# txt1 = "hello"
# txt2 = "world"
# print((txt1 + txt2+", ")*3)

# #Case Conversion
# txt3 = "hansh"
# print(txt3.capitalize())
# print(txt3.upper())

# #capital each word
# print("hello world from python".title())

# # swapcase() → Change uppercase ↔ lowercase
# txt4 = "PyThOn"
# print(txt4.swapcase())


# # Searching in Strings

# # find(substring) → Index of first occurrence
# txt5 = "hello world from python"
# print(txt5.find("ghnjm,"))

# # rfind(substring) → Index of last occurrence
# print("a Python".rfind("Pyt"))

# # index(substring) → Like find() but error if not found
# print("hansh".index("s"))

# count(substring) → Count occurrences
print("Rhododendron".count("w"))

# # Checking Strings
# print("hansh".startswith("h"))
# print("hansh".endswith("h"))


# print("Python".isalpha())   # True (only letters)
# print("12345".isdigit())    # True (only digits)
# print("Python123".isalnum()) # True (letters+digits)
# print("   ".isspace())      # True (only spaces)


# print("hansh raj joshi".replace("joshi","Raja"))

# print("Hansh is a \"good\" Boy ")


text = 'Ramesh'


new_text = text.replace("Ram","Dim")

print(new_text)