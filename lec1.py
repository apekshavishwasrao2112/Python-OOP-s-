'''
Constructor:
    Constructor is the special method within a  class that is automaically called
when a new object (instance) is of that class is created.

- It's a primary  purpose is to initialize the attributes of the object and perform
any necessary setup for the object's initial state.
'''

class Product():

    def __init__(self): #default constructor
        print("Hello Constructor....")
        self.proid=101
        self.proname="Laptop"
        self.propice=45000
        self.proqty=2
    
    def displayPro(self):
        print("Product ID: ",self.proid)
        print("Product Name: ",self.proname)
        print("Product Price: ",self.propice)
        print("Product Qty: ",self.proqty)


pro1=Product()   #....here no need to call again class inside the function __init__(self)
pro1.displayPro()  #..directly display the product ..for more info see the previous 
                    #    example from class file Lec-1

print("\n---------------")
pro2=Product()  #...for each product constructor only one time called
pro2.displayPro()