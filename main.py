#12

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def display(self):
        print(self.name, self.age)
        
person = Person("김동찬", 22)

person.display()