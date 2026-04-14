class student:
    grade = 10
    name = "penguin"

    def introduction(self):
        print("Hi I am a student")
    
    def details(self):
        print("my name is", self.name)
        print("i study in grade", self.grade)

ob1 = student()
ob1.introduction()
ob1.details()
