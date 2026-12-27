class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def get_marks(self):
        return self.marks
    def set_marks(self,marks):
        self.marks = marks

s1 = Student("Tanaya",85)
print("old marks:", s1.get_marks())
s1.set_marks(90)
print("new marks", s1.get_marks())