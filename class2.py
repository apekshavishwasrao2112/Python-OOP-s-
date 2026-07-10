class Employee:

    def accept(self):
        self.empid=int(input("Enter the Employee ID: "))
        self.empname=input("Enter the Employee Name: ")
        self.empsalary=float(input("Enter the Employee Salary: "))

    
    def display(self):
        print("Employee ID: ", self.empid)

        print("Employee Name: ", self.empid)

        print("Employee Salary: ", self.empsalary)


emp1=Employee()
emp1.accept()
print("\n-----------------------")
emp2=Employee()
emp2.accept()
print("\n-----------------------")
emp3=Employee()
emp3.accept()
print("\n-----------------------")
emp4=Employee()
emp4.accept()
print("\n-----------------------")

emp1.display()
print("\n")
emp2.display()
print("\n")
emp3.display()
print("\n")
emp4.display()
print("\n")


