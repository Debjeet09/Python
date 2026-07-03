belt = [""] * 8

def update():
    s = int(input("Enter the slot number"))
    p = input("Enter the Product:")
    belt[s] = p

def check():
    s = int(input("Enter the Slot: "))
    print("Product:", belt[s])

def find():
    p = input("Enter Product: ")
    if p in belt:
        print("Found at Slot", belt.index(p))
    else:
        print("Product Not Found")

def full():
    if "" in belt:
        print("Belt Not Full")
    else:
        print("Belt Full")

while True:
    print("\n1.Update\n2.Check\n3.Find\n4.Full\n5.Exit")
    ch = int(input("Enter Choice: "))

    if ch == 1:
        update()
    elif ch == 2:
        check()
    elif ch == 3:
        find()
    elif ch == 4:
        full()
    elif ch == 5:
        break
    else:
        print("Invalid Choice")