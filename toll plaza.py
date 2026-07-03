q = []
size = 5

def enqueue():
    if len(q) == size:
        print("Queue Full")
    else:
        q.append(input("Enter Vehicle: "))

def dequeue():
    if len(q) == 0:
        print("Queue Empty")
    else:
        print("Removed:", q.pop(0))

def display():
    print(q)

while True:
    print("\n1.Enqueue\n2.Dequeue\n3.Display\n4.Exit")
    ch = int(input("Enter Choice: "))

    if ch == 1:
        enqueue()
    elif ch == 2:
        dequeue()
    elif ch == 3:
        display()
    elif ch == 4:
        break
    else:
        print("Invalid Choice")