\
Created on Wed Jan 21 17:27:54 2026

@author: debje


t1=("Debjeet", "Debasis","dutta")
print(t1)


   
marks = []

for i in range(5):
    marks.append(int(input(f"Enter marks {i+1}: ")))

t2 = tuple(marks)
print(t2)
'''
print(sum(t2))
'''
total=0;
for m in t2:
    total=total+m;
print(total)
 
   
t3 = (t1, t2)
print(t3)

n=int(input("enter the number you want to search:"))
if n in t3:
   print("Number is there:")
else:
        print("Number is not available")
        
fruits=("Apple","Mango","Grapes","Orange","Banana")
n=input("Enter the Fruit name you want to search:")   
if n in fruits:
    print(n,"is available")
else:
    print("Not available")   \
        
cities = []

for i in range(5):
    city = input("Enter city name: ")
    cities.append(city)

city_tuple = tuple(cities)
print(city_tuple)

print(cities)
for city in city_tuple:
    count = 0
    for ch in city:
        count += 1
    print( count)
    
