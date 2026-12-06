
isNum = True

while isNum:
    try:
        monthly_salary = float(input("Enter your Monthly Salary: "))
        isNum = False
    except ValueError:
        print("Only numbers are needed!")

yearly_income_amt = monthly_salary * 12

print("Hre is your yearly income : ",yearly_income_amt)

# IF INCOMEIS LESS THENB 1000000
if(yearly_income_amt<=1000000):
    tax_amount = yearly_income_amt*0.01
    remaining_amt = yearly_income_amt - tax_amount
    print("Your Tax amount is: ",tax_amount,"Your Ramaing balance is : ",remaining_amt)

    # if amont is greater than 1000000 and less then 2000000
elif(yearly_income_amt>1000000 and yearly_income_amt<=1500000):
    first_10_lakh = 1000000*.01
    next_5_lakh = (yearly_income_amt-1000000)*0.1
    tax_amount = first_10_lakh + next_5_lakh
    remaining_amt = yearly_income_amt - tax_amount
    print("Your Tax amount is: ",tax_amount,"Your Ramaing balance is : ",remaining_amt)
    
elif(yearly_income_amt>1500000 and yearly_income_amt<=2500000):
    first_10_lakh = 1000000*.01
    next_5_lakh = 500000*0.1
    next_10_lakh = (yearly_income_amt-1500000)*0.2
    tax_amount = first_10_lakh + next_5_lakh + next_10_lakh
    remaining_amt = yearly_income_amt - tax_amount
    print("Your Tax amount is: ",tax_amount,"Your Ramaing balance is : ",remaining_amt)
    
elif(yearly_income_amt>2500000 and yearly_income_amt<=4000000):
    first_10_lakh = 1000000*.01
    next_5_lakh = 500000*0.1
    next_10_lakh = 1000000*0.2
    next_15_lakh = (yearly_income_amt - 2500000)*0.1
    tax_amount = first_10_lakh + next_5_lakh + next_10_lakh + next_15_lakh
    remaining_amt = yearly_income_amt - tax_amount 
    print("Your Tax amount is: ",tax_amount,"Your Ramaing balance is : ",remaining_amt)

else:
    first_10_lakh = 1000000*.01
    next_5_lakh = 500000*0.1
    next_10_lakh = 1000000*0.2
    next_15_lakh = 1500000*0.27
    other_amount = (yearly_income_amt - 4000000)*0.29
    tax_amount = first_10_lakh + next_5_lakh + next_10_lakh + next_15_lakh + other_amount
    remaining_amt = yearly_income_amt - tax_amount 
    print("Your Tax amount is: ",tax_amount,"Your Ramaing balance is : ",remaining_amt)
    
    