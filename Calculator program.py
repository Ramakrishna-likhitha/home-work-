num1=int(input("enter any number"))
num2=int(input("enter other number"))
print("enter what operation do you want to perform")
print("1:addition")
print("2:subtraction")
print("3:multiplication")
print("4:division")
choice=int(input("enter your choice"))
if(choice==1):
    print(f"{num1}+{num2}={num1+num2}")
elif choice==2:
    print(f"{num1}-{num2}={num1-num2}")
elif choice==3:
    print(f"{num1}*{num2}={num1*num2}")
elif choice==4:
    if(num2!=0):
       print(f"{num1}/{num2}={num1/num2}")
    else:
       print("enter valid")