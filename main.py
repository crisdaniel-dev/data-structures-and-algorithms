from stack import Stack
from priority import PriorityQueue

class CafeteriaDispatch:
    
    def __init__(self):
        self.s = Stack()
        self.pq = PriorityQueue()
        
    def process_orders(self, data):
        if data <= 0:
            return f"Invalid order code skipped: {data}"
        if data % 5 == 0:
            self.s.push(data)
        elif data > 20:
            self.pq.enqueue(1,data)
        elif data % 2 == 0:
            self.pq.enqueue(2, data)
        elif data % 2 != 0:
            self.pq.enqueue(3, data)
           
        if self.s.count() == 3:   
            while not self.s.is_empty():
                 top = self.s.pop()
                 self.pq.enqueue(2, top)
        
    def display(self):
        return self.pq.display()
    
    def display_stack(self):
        if self.s.is_empty():
            return "Empty"
        return self.s.display()