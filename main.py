#4

class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
Person = person("김동찬", 22)

print(Person.name)
print(Person.age)