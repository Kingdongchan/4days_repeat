#9

class Person:
    def __init__ (self, name, age):
        self.name = name
        self.age = age
        
    def add_years(self, years):
        print(self.age + years)
        
person = Person("김동찬", 22)

person.add_years(5)