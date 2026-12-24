# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks

#     def avg(self):
#         total=0
#         for i in self.marks:
#             total+=i
#         return total/len(self.marks)

#     def grade(self):
#         average=self.avg()
#         if average>=85:
#             return "A"
#         elif average>=70:
#             return "B"
#         elif average>=50:
#             return "C"
#         else:
#             return "Fail"

# Student1 = Student("Priyal",[50,60,90])
# Student2 = Student("Priya",[50,20,60])

# print(Student1.name)
# print(Student1.avg())
# print(Student1.grade())

# print(Student2.name)
# print(Student2.avg())
# print(Student2.grade())

        
#-------------------------------------------------

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner=owner
        self.balance=balance

    def deposit(self, amount):
        self.balance+=amount

    def withdraw(self, amount):
        if(amount<=self.balance):
            self.balance-=amount
        else:
            print("Insufficient balance")

    def show_balance(self):
        print(f"Owner= {self.owner}")
        print(f"Balance= {self.balance}")


account=BankAccount("Priyal", 1000)

account.deposit(500)
account.withdraw(200)
account.withdraw(5000)
account.show_balance()
