class students:
    def __init__(self,name,reg_no,department,course):
        self.name=name
        self.reg_no=reg_no
        self.department=department
        self.course=course

    
    def display(self):
            print("Name",self.name)
            print("reg_no",self.reg_no)
            print("departmnet",self.department)
            print("course",self.course)
    
s1=students(
     "Rupa",
     192319012,
     "BME",
     "Python Programming"
)

s2=students(
     "Divya",
     192319013,
     "BME",
     "Python"
)

s1.display()
s2.display()

