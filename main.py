#21

keyword = input()

class Person:
    def __init__ (self, name, age):
        self.name = name
        self.age = age
    
class PersonManger:
    def __init__(self):
        self.members = []
        
    def add (self, name, age):
        person = Person(name, age)
        self.members.append(person)
        
    def read_by_name(self, keyword):
        for member in self.members:
            if member.name == keyword:
                return member
        return None
        
manager = PersonManger()
manager.add("김동찬", 22)
manager.add("공욱재", 27)
result = manager.read_by_name(keyword)
if result:
    print(result.name, result.age)
    
