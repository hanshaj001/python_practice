
isNum = True

while isNum:
    try:
        monthly_salary = float(input("Enter your Monthly Salary: "))
        isNum = False
    except ValueError:
        print("Only numbers are needed!")

yearly_income_amt = monthly_salary * 12

print("Here is your yearly income:", yearly_income_amt)

if yearly_income_amt <= 1000000:
    tax_amount = yearly_income_amt * 0.01
    print("Tax on income at 1%:", tax_amount)

    remaining_amt = yearly_income_amt - tax_amount
    print("Your Tax amount is:", tax_amount, "Your Remaining balance is:", remaining_amt)

elif yearly_income_amt > 1000000 and yearly_income_amt <= 1500000:
    first_10_lakh = 1000000 * 0.01
    print("Tax on first 10 lakh at 1%:", first_10_lakh)

    next_5_lakh = (yearly_income_amt - 1000000) * 0.1
    print("Tax on remaining income at 10%:", next_5_lakh)

    tax_amount = first_10_lakh + next_5_lakh
    remaining_amt = yearly_income_amt - tax_amount
    print("Your Tax amount is:", tax_amount, "Your Remaining balance is:", remaining_amt)

elif yearly_income_amt > 1500000 and yearly_income_amt <= 2500000:
    first_10_lakh = 1000000 * 0.01
    print("Tax on first 10 lakh at 1%:", first_10_lakh)

    next_5_lakh = 500000 * 0.1
    print("Tax on next 5 lakh at 10%:", next_5_lakh)

    next_10_lakh = (yearly_income_amt - 1500000) * 0.2
    print("Tax on remaining income at 20%:", next_10_lakh)

    tax_amount = first_10_lakh + next_5_lakh + next_10_lakh
    remaining_amt = yearly_income_amt - tax_amount
    print("Your Tax amount is:", tax_amount, "Your Remaining balance is:", remaining_amt)

elif yearly_income_amt > 2500000 and yearly_income_amt <= 4000000:
    first_10_lakh = 1000000 * 0.01
    print("Tax on first 10 lakh at 1%:", first_10_lakh)

    next_5_lakh = 500000 * 0.1
    print("Tax on next 5 lakh at 10%:", next_5_lakh)

    next_10_lakh = 1000000 * 0.2
    print("Tax on next 10 lakh at 20%:", next_10_lakh)

    next_15_lakh = (yearly_income_amt - 2500000) * 0.1
    print("Tax on remaining income at 10%:", next_15_lakh)

    tax_amount = first_10_lakh + next_5_lakh + next_10_lakh + next_15_lakh
    remaining_amt = yearly_income_amt - tax_amount
    print("Your Tax amount is:", tax_amount, "Your Remaining balance is:", remaining_amt)

else:
    first_10_lakh = 1000000 * 0.01
    print("Tax on first 10 lakh at 1%:", first_10_lakh)

    next_5_lakh = 500000 * 0.1
    print("Tax on next 5 lakh at 10%:", next_5_lakh)

    next_10_lakh = 1000000 * 0.2
    print("Tax on next 10 lakh at 20%:", next_10_lakh)

    next_15_lakh = 1500000 * 0.27
    print("Tax on next 15 lakh at 27%:", next_15_lakh)

    other_amount = (yearly_income_amt - 4000000) * 0.29
    print("Tax on income above 40 lakh at 29%:", other_amount)

    tax_amount = first_10_lakh + next_5_lakh + next_10_lakh + next_15_lakh + other_amount
    remaining_amt = yearly_income_amt - tax_amount
    print("Your Tax amount is:", tax_amount, "Your Remaining balance is:", remaining_amt)
