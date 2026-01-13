#15

class Person:
    def __init__ (self,name,age):
        self.name = name
        self.age = age
        
    def __str__ (self):
        return self.name + " " + str(self.age)
    
person = Person("김동찬", 27)
print(person)

