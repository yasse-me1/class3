#1.Person klassini yaratish va unga greet() metodini qo‘shish
class Person:
    def __init__(self, name, age):
        self.ism = name
        self.yosh = age

    def greet(self):
        return f"My name is {self.ism} and I am {self.yosh} years old."

shaxs = Person("Jasmina", 16)
print(shaxs.greet())
        
#2.Calculator klassini yaratib, standart qiymat bilan metod yozish. 
class Calculator:
    def __init__(self , sana = 17, hafta_kun = "juma"):
        self.date = sana
        self.week = hafta_kun
    def greet(self):
        return f"Bugungi sana {self.date} bugun {self.week}"
kalendar = Calculator()
print(kalendar.greet())
#3.Standart qiymat qabul qiluvchi funksiya yozish (def hello(name="Foydalanuvchi"))
class Default:
    def hello(name="Foydalanuvchi"):
        return f"Salom, {name}!"

    print(hello())      
    print(hello("Jasmina"))
#4.Metod ichida obyektning xususiyatlarini o‘zgartirish bo‘yicha mashq bajarish.
class Talaba:
    def __init__(self, ism, yosh):
        self.ism = ism
        self.yosh = yosh

    def yangilash(self, yangi_ism, yangi_yosh):
        self.ism = yangi_ism
        self.yosh = yangi_yosh

    def malumot(self):
        return f"Talaba ismi: {self.ism}, yoshi: {self.yosh}"
talaba1 = Talaba("Jasmina", 16)
print(talaba1.malumot())

talaba1.yangilash("Muslima", 14)
print(talaba1.malumot())
#5.Bir nechta obyekt yaratib, ularning metodlarini chaqirish.
class Car:
    def __init__(self, model, narx):
        self.model = model
        self.narx = narx

    def malumot(self):
        return f"Modeli: {self.model}, Narxi: {self.narx}"
car1 =Car("Mercedes" , 130000)
car2 = Car("BMW" , 120000)

print(car1.malumot())
print(car2.malumot())
