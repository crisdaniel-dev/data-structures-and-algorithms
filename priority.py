from node import Node

class PriorityQueue:
    
    def __init__(self):
        self.__front = None
        
    def enqueue(self, priority, data):
        node = Node(data, priority)
        if not self.__front:
            self.__front = node
        elif priority < self.__front.priority:
            node.next = self.__front
            self.__front = node
        else:
            current = self.__front
            while current.next is not None and current.next.priority <= priority:
                current = current.next
            node.next = current.next
            current.next = node
            
    def dequeue(self):
        if not self.__front:
            return None
        front = self.__front
        self.__front = self.__front.next
        return front
    
    def display(self):
        if not self.__front:
            return None
        current = self.__front
        output = ""
        
        while current:
            output += f"{current.data} (p={current.priority})"
            current = current.next
        
        return output.strip()
    
        