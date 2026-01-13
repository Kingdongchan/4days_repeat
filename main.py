#22

idx = int(input())
new_age = int(input())

class Person:
    def __init__ (self, name, age):
        self.name = name
        self.age = age
        
class PersonManager:
    def __init__(self):
        self.members = []
    
    def add(self, name, age):
        person = Person(name, age)
        self.members.append(person)
    
    def update(self, idx, new_age):
        self.members[idx].age = new_age
    
    def read_all(self):
        for idx, member in enumerate(self.members):
            print(idx, member.name, member.age)
        
manager = PersonManager()
manager.add("김동찬", 27)
manager.add("정승훈", 22)
manager.add("공욱재", 21)
manager.update(idx, new_age)
manager.read_all()

