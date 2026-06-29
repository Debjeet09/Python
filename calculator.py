a=int(input("Enter the first number:"))
b=int(input("Enter the secomd number:"))
while True:
   print("1. add ")
   print("2. sub ")
   print("3. mul ")
   print("4. div ")
   print("5. mod ")
      
   ch=int(input("enter the choice"))
   if (ch==1):
       print("Add is:",a+b)
   elif(ch==2):
       print("sub is:",a-b)
   elif(ch==3):
       print("mul is:",a*b)
   elif(ch==4):
       print("div is:",a/b)
   elif(ch==5):
       print("sub is:",a%b)
       break
   else:
        print("Invalid choice")
  