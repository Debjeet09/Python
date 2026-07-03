back = []
forward = []
current = "Home"

def visit():
    global current, forward
    back.append(current)
    current = input("Enter Place: ")
    forward = []

def goback():
    global current
    if back:
        forward.append(current)
        current = back.pop()
    else:
        print("No Previous Place")

def goforward():
    global current
    if forward:
        back.append(current)
        current = forward.pop()
    else:
        print("No Forward Place")

while True:
    print("\nCurrent:", current)
    print("1.Visit\n2.Back\n3.Forward\n4.Exit")
    ch = int(input("Enter Choice: "))

    if ch == 1:
        visit()
    elif ch == 2:
        goback()
    elif ch == 3:
        goforward()
    elif ch == 4:
        break
    else:
        print("Invalid Choice")