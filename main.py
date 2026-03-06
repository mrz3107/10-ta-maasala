#1
class Calculator:
    
    @staticmethod
    def qoshish(a, b):
        return a + b

natija = Calculator.qoshish(5, 3)
print("Natija:", natija)

#2
class NumberUtils:
    @staticmethod
    def is_even(number):
        if number % 2 == 0:
            return True
        else:
            return False

print(NumberUtils.is_even(10))
print(NumberUtils.is_even(7))

#3
class TextUtils:
    
    @staticmethod
    def count_characters(text):
        return len(text)

print(TextUtils.count_characters("Python"))

#4
class Student:
    school = "New Uzbekistan University"

    @classmethod
    def get_school(cls):
        return cls.school

print(Student.get_school())

#5
class Student:
    school = "New Uzbekistan University"

    @classmethod
    def get_school(cls):
        return cls.school

    @classmethod
    def change_school(cls, new_name):
        cls.school = new_name

Student.change_school("MIT")
print(Student.get_school())

#6
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, data):
        name, age = data.split("-")
        return cls(name, int(age))

p1 = Person.from_string("Ali-20")
print(p1.name, p1.age)

#8
class Product:

    def __init__(self, name, price):
        self.name = name
        self.price = price

    @classmethod
    def create_product(cls, name, price):
        return cls(name, price)

p = Product.create_product("Phone", 1000)
print(p.name, p.price)

#9
class MathHelper:

    @staticmethod
    def find_max(a, b, c):
        return max(a, b, c)

print(MathHelper.find_max(3, 7, 5))