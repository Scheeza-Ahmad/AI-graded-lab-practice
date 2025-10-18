class Person:
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender
    
    def display(self):
        print(f'name:{self.name}')
        print(f'age:{self.age}')
        print(f'gender:{self.gender}')
        
obj1=Person('scheeza',21,'f')
obj1.display()