#24

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
class PersonManager:
    def __init__(self):
        self.members = []
        
    def add(self, name, age):
        person = Person(name, age)
        self.members.append(person)
        
    def get_count(self):
        return len(self.members)
    
manager = PersonManager()
manager.add("김동찬", 27)
manager.add("공욱재", 22)
manager.add("정승훈", 21)
print(manager.get_count())
