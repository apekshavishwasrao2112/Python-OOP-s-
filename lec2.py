'''
------same code but some concept
pro3=Product(111, 'book', 200, 2) our this object goes in the new born 
function   def __init__(self, proid , proname , proprice , proqty):
not goes in the old function  def __init__(self):

pro1=Product()  
pro1.displayPro() ....if we run this its show the missing 4 value error 
               because it is empty  pro1=Product() 
               is also goes new born function 
'''

class Product():

    def __init__(self):
        print("Hello Constructor....")
        self.proid=101
        self.proname="Laptop"
        self.propice=45000
        self.proqty=2

    def __init__(self, proid , proname , proprice , proqty):
        self.proid=proid
        self.proname=proname
        self.propice=proprice
        self.proqty=proqty
    
    def displayPro(self):
        print("Product ID: ",self.proid)
        print("Product Name: ",self.proname)
        print("Product Price: ",self.propice)
        print("Product Qty: ",self.proqty)

'''
pro1=Product()   #....here no need to call again class inside the function __init__(self)
pro1.displayPro()  #..directly display the product ..for more info see the previous 
                    #    example from class file Lec-1

print("\n---------------")
pro2=Product()  #...for each product constructor only one time called
pro2.displayPro()
 '''

pro3=Product(111, 'book', 200, 2)  #..here we pass diect values 
pro3.displayPro()

print("\n-------------------")

pro4=Product(112, 'table', 5000, 1)
pro4.displayPro()