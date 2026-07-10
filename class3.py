class Account():

    def createAccount(self):
        self.accono=int(input("Enter the account no: "))
        self.name=input("Enter your name: ")
        self.accobal=int(input("Enter the balance: "))
    
    def displayAccount(self):
        print("\n-------------Bank of India--------------------")
        print("Account Number: ",self.accono)
        print("Customer Name: ",self.name)
        print("Account Balance: ",self.accobal)


list=[]

while True:
    accobj=Account()
    accobj.createAccount()
    list.append(accobj)

    ct=int(input("\nDo you want to add another account press 1 to stop press 2:  "))
    if ct!=1:
        break

print("\n-----------------------------------")

for i in list:
    i.displayAccount()
    

