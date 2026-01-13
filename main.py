#20

idx = int(input())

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
        
    def read_by_index(self, idx):
        return self.members[idx]
    

manager = PersonManager()
manager.add("김동찬", 22)
manager.add("공욱재", 27)

result = manager.read_by_index(idx)
print(result.name, result.age)