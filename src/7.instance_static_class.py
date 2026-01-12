class Employee :
    company ="C company"

    def __init__(self , name , salary):
        self.name = name ;
        self.salary =salary;

    # instance method : this is the default method
    def get_salary(self):
        return f"The slary is {self.salary}"
    
    @staticmethod
    def salary_in_usd(salary):
        usd = salary / 90
        return f"The salary in USD is {usd}"
    """
    The Problem:
    When you change company using your classmethod, you want ALL employees to see the new company name.

    so classmethod is used
    """
    @classmethod
    def comapany_change(cls,nc):
        cls.company= nc
        return f"The new company is {nc}"


person1 = Employee("boss",213321)
print(person1.company)
print(person1.get_salary())
print(person1.salary_in_usd(123321))
print(person1.comapany_change("beetle"))
print(person1.company)