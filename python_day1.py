#sum of 2 number a and b 
a=int(input("enter 1 st number:"))
b=int(input("enter 2 nd number:"))
sum=a+b
print(f"the sum is {sum}")

#area of rect 
length=int(input("enter len:"))
breadth=int(input("enter breadth:"))
area=length*breadth
print(f"the area of rect is :{area}")
print(type(area))

#elidgibily for vote 
age=int(input("enter your age:"))
if age>18:
    print("elidgible for vote")
else:
    print(" Not elidgible for vote")

#easy calculator
a=int(input("enter 1 st number:"))
b=int(input("enter 2 nd number:"))
op=input("enter the operator")
if op=="+":
    print(a+b)
elif op=="-":
    print(a-b)  
elif op=="*":
    print(a*b)  
elif op=="/":
    print(a/b) 
elif op=="**":
    print(a**b)     