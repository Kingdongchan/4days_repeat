#7

class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        
members = []
members.append(Person("김동찬",22))
members.append(Person("정승훈",24))
members.append(Person("공욱재",27))


for member in members:
    print(member.name, member.age)
