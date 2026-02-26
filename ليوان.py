 
def depositt(Balance):
  deposit=float(input("enter...: "))
  Balance+=deposit
  return Balance

def withdraww(Balance):
  withdraw=float(input("enter...:"))
  if withdraw <= Balance:
    withdraw-=Balance
  else :
    print("balance not")
  return Balance

def check_balance(Balance):
  print(Balance)
  return Balance

Balance=float(input("enter your inital balance: "))
choice=0
while choice !=4:
 print("1-debosit")
 print("2-withdraw")
 print("3-check balance")
 print("exit")
 choice=int(input(""))
 if choice==1:
  Balance=depositt(Balance)
 if choice==2:
  Balance= withdraww(Balance)
 if choice==3:
  Balance=check_balance(Balance)

