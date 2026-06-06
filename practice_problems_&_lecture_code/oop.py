# class student:
#     subject = "python"
#     collage = "ABC"
#     year = "3rd"

# stu1 = student()
# stu2 = student()

# print(stu1.subject,stu1.collage,stu1.year) 


# class student:
#     def __init__(self):
#         print("constructor is called...")

# student()


# class student:
#     def __init__(self,name,cgpa):
#         self.name = name
#         self.cgpa = cgpa

# stu1 = student("om",8.5)
# stu2 = student("tejas",8.6)
# stu3 = student("shivtej",8.7)

# print(stu1.name,stu1.cgpa)


# class student:
#     collage_name = "ABC collage"
#     PI = 3.14

#     def __init__(self,name,cgpa):
#         self.name = name
#         self.cgpa = cgpa

# stu1 = student("om",9.8)

# print(stu1.cgpa)
# print(student.PI)



# class Laptop:
#     storage_type = "ssd"

#     def __init__(self,RAM,storage):
#         self.RAM = RAM
#         self.storage = storage

#     def get_info(self):  #instance method
#         print(f"Laptop has {self.RAM} RAM & {self.storage} storage,{self.storage_type} storage_type")

# L1 = Laptop("8GB","1TB")

# L1.get_info()



# class Laptop:
#     storage_type = "ssd"

#     def __init__(self,RAM,storage):
#         self.RAM = RAM
#         self.storage = storage

#     @classmethod
#     def get_storage_type(cls):
#         print(f"storage type is : {cls.storage_type}")

#     def get_info(self):  #instance method
#         print(f"Laptop has {self.RAM} RAM & {self.storage} storage,{self.storage_type} storage_type")

# L1 = Laptop("8GB","1TB")

# # L1.get_info()
# L1.get_storage_type()
# Laptop.get_storage_type()


# class Laptop:
#     storage_type = "ssd"

#     def __init__(self,RAM,storage):
#         self.RAM = RAM
#         self.storage = storage

#     @classmethod
#     def get_storage_type(cls):
#         print(f"storage type is : {cls.storage_type}")

#     @staticmethod
#     def calc_discount(price,discount):
#         final_price = price - (discount * price/100)
#         print(f"discount price = {final_price}")

#     def get_info(self):  #instance method
#         print(f"Laptop has {self.RAM} RAM & {self.storage} storage,{self.storage_type} storage_type")

# L1 = Laptop("8GB","1TB")

# # # L1.get_info()
# # L1.get_storage_type()
# # Laptop.get_storage_type()

# L1.calc_discount(40000,10)


# class bankAccount:
#     def __init__(self,name,balance):
#         self.name = name
#         self.__balance = balance
    
#     def get_balance(self):
#         return self.__balance
    
#     def set_balance(self,newBalance):
#         self.__balance = newBalance

# acc1 = bankAccount("om teke",50_000)
# print(acc1.name,acc1.get_balance())
# acc1.set_balance(60_000)

# print(acc1.name,acc1.get_balance())


# class Employee:
#     start_time = "10am"
#     end_time = "6pm"

# class teacher(Employee):
#     def __init__(self,subject):
#         self.subject = subject

# t1 = teacher("maths")

# print(t1.subject,t1.start_time,t1.end_time)

#muti inheretance
# class Employee:
#     start_time = "10am"
#     end_time = "6pm"

# class adminstaff(Employee):
#     def __init__(self,role):
#         self.role = role

# class accountant(adminstaff):
#     def __init__(self,role,salary):
#         super().__init__(role)
#         self.salary = salary

# A1 = accountant("CA",25000)

# print(A1.role,A1.salary,A1.start_time,A1.end_time)

#multiple inheritance
class teacher:
    def __init__(self,salary):
        self.salary = salary

class student:
    def __init__(self,cgpa):
        self.cgpa = cgpa

class TA(teacher,student):
    def __init__(self, salary,cgpa,name):
        super().__init__(salary)
        student.__init__(self,cgpa)
        self.name = name

TA1 = TA(25000,9.8,"om")

print(TA1.name,TA1.cgpa,TA1.salary)


#Abstraction
from abc import ABC,abstractmethod
class animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass
    
class lion(animal):
    def make_sound(self):
        print("Roar")

class cat(animal):
    def make_sound(self):
        print("meow")

l1 = lion()
l1.make_sound()
c1 = cat()
c1.make_sound()