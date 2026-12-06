Account ={
    1 :{
        'name' : 'Ram',
        'amount' : 123
    },
    2 :{
        'name' : 'gopal',
        'amount' : 3234
    }
}

account_numner = int(input("enter your aaccount number : "))

if(account_numner in Account):
   user_request =  input(("what do you want to do , withdraw or deposit: "))
   if(user_request == 'deposit'):
    user_Deposit =  int(input(("enter depo amt  :")))
    Account[account_numner]['amount'] = Account[account_numner]['amount'] + user_Deposit
    print("Your new balance is : ",Account[1]['amount'])
    if(user_request == 'withdraw'):
       withdraw_amoint = int(input("enter witdraw amount: "))
       if(withdraw_amoint>)

else :
    print("please entetr correct account number : ")

