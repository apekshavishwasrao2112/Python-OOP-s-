class Account():

    def inputdata(self):
        self.bankna=input("Enter the Name of Bank: ")
        self.accono=int(input("Enter the Account Number: "))
        self.custName=input("Enetr the Customer Name: ")
        self.bal=int(input("Enter the Balance: "))
    
    def display(self):
        print("\nBank Name: " ,self.bankna)
        print("\nAccount Number: " ,self.accono)
        print("\nCustomer Name: " ,self.custName)
        print("\nBalance: " ,self.bal)


class SavingAccount(Account):

    '''
    super() is a parent  class , call to it's same name method of base class
    super().inputdata() we can write this to call parent class same method without writting another name
    recursion means call to itself
    '''
  
    def inputdata(self):
        super().inputdata()
        self.interestRate=float(input(f"Enter the Total interest %: "))
        self.year=int(input("Enter the number of Year for interest: "))

     
    def display(self):
        super().display()
        self.divInterest=self.interestRate/100
        self.total=self.bal*self.divInterest*self.year
        print("Total Interest of ", self.year, "Years is: " , self.total)


class CurrentAccount(Account):

    def inputdata(self):
        super().inputdata()
        self.companyName=input("Enter the Company Name:")

    def display(self):
        super().display() 
        print("Company Name: " , self.companyName)


sav=SavingAccount()
cur=CurrentAccount()

print("\n-------------Saving Account----------------")
sav.inputdata()
sav.display()

print("\n-------------Currentt Account----------------")
cur.inputdata()
cur.display()


    