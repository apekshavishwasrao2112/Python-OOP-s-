#Inheritance - attribute and behaviouse of one class we can use in another class is called inheritance.  Inheritnace  always follow  the "Is a"  realtionship. (means: apple is a fruit ,  mango is a fruit ...so parent is fruit , child are apple , mango)

class Base: #Parent class , Super class , Base class

    def show(self):
        print("Hello base")


class Derived1(Base):  #Child class , Sub class , Derived class
    def display(self):
        self.show()
        print("Hello display")
            

d1=Derived1()
d1.display()