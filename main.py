#5

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
person =Person("김동찬", 24)
person.name = "공욱재"
person.age = 27

print(person.name)
print(person.age)