class Employee:

    def accept(self):
        self.empid=int(input("Enter the Employee ID: "))
        self.empname=input("Enter the Employee Name: ")
        self.empsal=float(input("Enter the Employee Salary: "))
    
    def display(self):
        print("Employee ID: ",self.empid)
        print("Employee Name: " , self.empname)
        print("Employee Salary: " , self.empsal)

class Manager(Employee):

    def getdata(self):
        self.accept()
        self.bonus=int(input("Enter Bonus Amount: "))

    
    def putdata(self):
     
        self.display()
        print("Manager Bonus: " , self.bonus)


class Developer(Employee):

    def inputdata(self):
        self.accept()
        self.noofhr=int(input("Enter the No Of Hours: "))

    def displaydata(self):
        self.display()
        print("Number of Hours: " , self.noofhr)


print("\n---------------Employee----------------")
mobj=Manager()
mobj.getdata()
print("\n--------------Developer-----------------")
doj=Developer()
doj.inputdata()

print("\n---------------Employee----------------")
mobj.putdata()
print("\n-------------Developer--------------------")
doj.displaydata()
