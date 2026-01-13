#17

class Person:
    def __init__ (self, name, age):
        self.name = name
        self.age = age
        
class PersonManger:
    def __init__(self):
        self.members = []
        
manager = PersonManger()
print(manager.members)