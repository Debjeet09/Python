blacklist = [101, 205, 309, 450]

spam = int(input("Enter Sender ID: "))

if spam in blacklist:
    print("Spam Detected")
else:
    print("Safe Email")