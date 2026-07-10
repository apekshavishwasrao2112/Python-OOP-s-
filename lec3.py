'''
---same code only we take the values for constructor
'''


class Product():


    def __init__(self, proid , proname , proprice , proqty):
        self.proid=proid
        self.proname=proname
        self.propice=proprice
        self.proqty=proqty
    
    def displayPro(self):
        print("\n----------------------------")
        print("Product ID: ",self.proid)
        print("Product Name: ",self.proname)
        print("Product Price: ",self.propice)
        print("Product Qty: ",self.proqty)

