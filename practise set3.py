class Employee:
    language = "Python" #This is a class attributes.
    salary = 50000

    def getInfo(self):
        print (f"The language is {self.language} and the salary is {self.salary}")
    def greet(self):
        print("Hello, welcome to the company!")
adarsh = Employee()
adarsh.greet()
adarsh.getInfo()

