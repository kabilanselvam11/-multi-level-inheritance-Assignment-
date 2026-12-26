class school:

    def schooldetails(self):
        self.schoolname = input("Enter school name:")
        self.address = input("Enter address:")


class student(school):

    def studentdetails(self):
        self.rollno = int(input("Enter roll number:"))
        self.name = input("Enter student name:")


class marks(student):

    def markdetails(self):
        self.m1 = int(input("Enter subject 1 mark:"))
        self.m2 = int(input("Enter subject 2 mark:"))
        self.m3 = int(input("Enter subject 3 mark:"))

    def display(self):
        total = self.m1 + self.m2 + self.m3
        average = total / 3

        print("School Name:", self.schoolname)
        print("Address:", self.address)
        print("Roll Number:", self.rollno)
        print("Student Name:", self.name)
        print("Total Marks:", total)
        print("Average:", average)


s1 = marks()

s1.schooldetails()
s1.studentdetails()
s1.markdetails()
s1.display()
