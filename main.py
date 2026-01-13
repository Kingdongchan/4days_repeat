#11

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def set_age(self, new_age):
        self.age = new_age
        
person = Person("김동찬", 22)
person.set_age(30)

print(person.age)