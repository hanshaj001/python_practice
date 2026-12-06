marks = {
    "Hansh" : 45,
    "Rohan" : 46,
}

print(marks,type(marks))
print(marks["Hansh"])
print(marks.items())
print(marks.keys())
print(marks.values())
marks.update({"Hansh" : 99 , "Ram": 65})
print(marks)

# print(marks["Hansh"]) # this will return error if there is no key of hansh1
# print(marks.get("Hansh1")) # this will return none if there is no key of hansh1


new_dict = {}
print(type(new_dict))
new_dict = dict()
print(new_dict)

account = {
    'name':'HAnsh',
    'account' : '65215420',
    'balance' : '55820',
    'type' : {
        'home':'hj',
        'business': 'ghjk'
    }
}

print(account['type']['home'])