import csv 

employess_mixed = [
    {"Name":"Ram","Age":25,"Department":"IT"},
    {"Name":"gopa;","Age":0},
    {"Name":"Ram","Age":25,"Department":"IT"}
]
with open("data.csv","w") as f:
    writer = csv.DictWriter(
        f,
        filednames = ["Name","Age","Department"],
        restval = "N/A",
        extrasaction = "igonore",
        quoting = csv.QUOTE_NONNUMERIC,
        quotechar = ""
    )
    writer.writeheader()
    writer.writerows(employess_mixed)
    with open('employee_clean.csv','r') as f:
        print(f.read())