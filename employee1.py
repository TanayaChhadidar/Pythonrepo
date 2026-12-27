class Employee:
    def __init__(self,empid,name,salery):
        self.empid=empid
        self.name=name
        self.salery=salery 
    def display(self):
        print("Empid:",self.empid)
        print("Name:",self.name)
        print("Salery:",self.salery)

e1= Employee(101,"Tanaya",50000)
e1.display()
    