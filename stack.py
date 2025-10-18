# Stack LIFO--->Last In First Out 
# last in --> append 
# first out-->pop 
# peek ka matlab hota hai last element jo add hua wa hai 
class Stack:
    def __init__(self):
        self.items=[]
    
    def is_empty(self):
        return len(self.items)==0
    
    def push(self,value):
        self.items.append(value)
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        else:
            print('Stack is empty')
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            print('Stack is empty')
            
    def display(self):
        for i in range(len(self.items)-1,-1,-1):
            print(self.items[i],'->',end=' ')
        
        print()

s=Stack()
s.push(6)
s.push(5)
s.display()
s.pop()
s.display()
print(f'The peek of the stack is : {s.peek()}')
            