#13

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def get_info(self):
        return self.name + " " + str(self.age)
    
    def display(self):
        info = self.get_info()
        print(info)
        
person = Person("김동찬", 22)

person.display()