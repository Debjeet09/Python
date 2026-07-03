prices = [20000, 30000, 45000, 50000, 55000, 70000]

target = int(input("Enter Price: "))

low = 0
high = len(prices) - 1
ans = -1

while low <= high:
    mid = (low + high) // 2

    if prices[mid] >= target:
        ans = mid
        high = mid - 1
    else:
        low = mid + 1

if ans != -1:
    print("First Product:", prices[ans])
else:
    print("No Product Found")