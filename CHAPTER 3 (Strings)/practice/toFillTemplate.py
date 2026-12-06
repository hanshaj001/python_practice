
letter1 = """
Hello <name>
You are Selected 
Date <Date>"""

name = "Hansh"
date = "2005/11/19"

letter = f"""
Hello {name}
You are Selected 
Date {date}"""

print(letter)

print(letter1.replace("<name>","Hansh").replace("<Date>","2030/11/19"))