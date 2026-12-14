
import os

print("Current directory:", os.getcwd())
print("Script directory:", os.path.dirname(os.path.abspath(__file__)))


# from pathlib import Path


# file_path = Path(__file__).parent

# # a = int(input("Enter numbner 1: "))
# # b = int(input("Enter numbner 2: "))

# # try:
# #     c = a/b
# #     print(c)
# # except Exception as zero_divison:
# #     print("ERror occoured ", zero_divison)

# f = open(file_path/"processed_file.txt",'w')
# try:
#     g = open('raw_file.txt','r')
#     content = g.read()
#     f.write(content)
# except Exception as e:
#     print("Error: ",e)
