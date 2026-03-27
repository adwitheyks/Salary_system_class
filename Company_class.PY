class salary_system:
    company_bonus = 10

    def __init__(self,name,salary):
        self.name = name
        self.salary = salary


    def actual_salary(self):
        print(f"Your actuall salary is {self.salary *(self.company_bonus/100 + 1)}")


E1 = salary_system("Ronald",4500)
E1.actual_salary()