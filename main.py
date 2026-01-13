#8

class Person:
    def __init__ (self, name, age):
        self.name = name
        self.age = age
        
    def show_name(self):
        print(self.name)
        
person = Person("김동찬", 22)

person.show_name()
        
        