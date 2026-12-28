class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def yearly_salary(self):
        return self.salary * 12

    def role(self):
        return "Employee"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def role(self):
        return "Manager"


employee = Employee("Asha", 70000)
manager = Manager("Priyal", 100000, 5)

print(employee.name, employee.yearly_salary(), employee.role())
print(manager.name, manager.yearly_salary(), manager.role(), manager.team_size)