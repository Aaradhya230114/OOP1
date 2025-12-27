class student:
    subject="maths"
    def __init__(self,roll):
        self.roll=roll
    def address1(self,address):
        self.address=address
    def getaddress(self):
        return self.address   
school=student(14)
print("my favourite subject is", school.subject,"my roll number is",school.roll)
(school.address1("West Bengal"))
print(school.getaddress())