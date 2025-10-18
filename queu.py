# Queue --> FIFO--->First In First Out
# enqueue-->append
# dequeue-->pop(0)
# peek-->first element
class Queue:
    def __init__(self):
        self.items=[]
    
    def is_empty(self):
        return len(self.items)==0
    
    def enqueue(self,value):
        self.items.append(value)
    
    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        else:
            print('Stack is empty')
    
    def peek(self):
        if not self.is_empty():
            return self.items[0]
        else:
            print('Stack is empty')
            
    def display(self):
        for i in range(len(self.items)):
            print(self.items[i],'->',end=' ')
        
        print()

s=Queue()
s.enqueue(6)
s.enqueue(5)
s.enqueue(25)
s.enqueue(15)
s.enqueue(57)

s.display()
s.dequeue()
s.display()
print(f'The peek of the stack is : {s.peek()}')
            