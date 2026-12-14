from main import CafeteriaDispatch

s = CafeteriaDispatch()

data = (12, 25, 7, 18, 0, -2, 31, 10, 14, 9, 20)
for i in data:
    hold = s.process_orders(i)
    if hold:
        print(s.process_orders(i))
    
   
print("\nPriority Queue (Front to Rear):")
print("Front ->",end=" ")
print(s.display(),end="")
print(" <- Rear\n")
print("Stack:")
print(s.display_stack())