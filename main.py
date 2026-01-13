#8

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def greet(self):
        print("안녕하세요")
        
person = Person("김동찬", 22)

person.greet()