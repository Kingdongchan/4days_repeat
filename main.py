#10

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def get_info(self):
        return self.name + " "+str(self.age)
    
person = Person("김동찬", 22)
info = person.get_info()

print(info)