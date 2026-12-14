from node import Node

class Stack:
    
    def __init__(self):
        self.__top = None
        
    def push(self, data):
        node = Node(data)
        node.next = self.__top
        self.__top = node
        
    def pop(self):
        if not self.__top:
            return None
        top = self.__top.data
        self.__top = self.__top.next
        return top
    
    def peek(self):
        if not self.__top:
            return None
        return self.__top.data
    
    def is_empty(self):
        if self.__top:
            return False
        else:
            return True
        
    def count(self):
        count = 0
        current = self.__top
        while current:
            count += 1
            current = current.next
        return count
    
    def display(self):
        if not self.__top:
            return None
        current = self.__top
        output = ""
        while current:
            output += str(current.data) + " "
            current = current.next
        return output.strip()