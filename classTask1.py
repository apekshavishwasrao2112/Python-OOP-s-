'''
1-create 2-display 3-search 4-delete 5-sort

'''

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
    

    print("\n1-Create\n2-Display\n3-Search\n4-Sort\n5-Delete")
    ch=int(input("\nEnter your choice: "))

    if ch==1:
            while True:
                 accobj=Account()
                 accobj.createAccount()
                 list.append(accobj)

                 ct=int(input("\nDo you want to add another account press 1 to stop press 2:  "))
                 if ct!=1:
                      break
                 print("\n-----------------------------------")
    
    elif ch==2:
         
         for i in list:
              i.displayAccount()

    elif ch==3: 
          b = False
          search = int(input("Enter the Account no to Search: "))
          for i in list:
               if search == i.accono:
                    print("Account Found:")
                    i.displayAccount()
                    b = True
                    break
          if not b:
               print("Account Not Available")

    elif ch==4:
          if not list:
               print("No accounts to sort.")
          else:
               print("Sort by: 1-Account Number 2-Name")
               sort_choice = int(input("Enter your choice: "))
               if sort_choice == 1:
                    list.sort(key=lambda x: x.accono)
                    print("Accounts sorted by Account Number.")
               elif sort_choice == 2:
                    list.sort(key=lambda x: x.name.lower())
                    print("Accounts sorted by Name.")
               else:
                    print("Invalid sort choice.")
               print("\nSorted Accounts:")
               for i in list:
                    i.displayAccount()
     
    elif ch==5: 
          b = False
          dele = int(input("Enter the Account no for delete Account: "))
          for i in list:
               if dele== i.accono:
                    print("Account Found")
                    print("\nDeleted Successfully....")
                    list.remove(i)
                    b = True
                    break
          if not b:
               print("Account Not Available")

        

    

    ct=int(input("\nDo you want to Continue press 1 to stop press 2:  "))
    if ct!=1:
        break

print("\n------------Thank You---------------")




    


