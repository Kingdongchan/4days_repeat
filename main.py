#19

class Person:
    def __init__ (self, name, age):
        self.name = name
        self.age = age
        
class PersonManger:
    def __init__(self):
        self.members =[]
        
    def add (self, name, age):
        person = Person(name, age)
        self.members.append(person)
        
    def read_all(self):
        for idx, member in enumerate(self.members):
            print(idx, member.name, member.age)
            
            
manager = PersonManger()
manager.add("김동찬", 22)
manager.add("고경명", 25)
manager.add("김재형", 21)
manager.read_all()