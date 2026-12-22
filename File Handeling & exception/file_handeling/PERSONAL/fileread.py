from pathlib import Path
file_path = Path(__file__).parent/"abc.txt"

# f = open(file_path)
# # f.write("Iam a nepali")
# content = f.read()
# print(content)
# f.close()
# # f = open("file.txt")
# # content = f.read()
# # print(content)
# # f.close()

# 
with open(file_path,'a+') as file :
    content = "I  want to learn python "
    file.write(content)
    a = file.read()
    print(a)
