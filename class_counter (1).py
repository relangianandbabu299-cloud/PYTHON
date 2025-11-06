class student:
    def __init__(self, x, y, z):
        self.name = x
        self.rollno = y
        self.marks = z       

    def display(self):
        print("student name: {}\nrollno: {}\nmarks: {}".format(self.name, self.rollno, self.marks))

s1 = student("durga", 101, 80)
s1.display()

s2 = student("anand", 379, 90)
s2.display()

s3 = student("jntu", 101, 100)
s3.display()


s4 = student("pavan", 255, 70)
s4.display()



s5 = student("premchand", 246, 99)
s5.display()

