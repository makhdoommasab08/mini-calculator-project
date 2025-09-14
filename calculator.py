print("welcome to simple calculator")
num1=float(input("enter first number:"))
num2=float(input("enter second number:"))
print("choose operation:+,-,*,/,**,%")
op=input("enter operation:")
if op=="+":
    print("result=",num1+num2)
elif op=="-":
    print("result=",num1-num2)
elif op=="*":
    print("result",num1*num2)
elif op=="/":
    print("result",num1/num2)
else:
    print("error:cannot divide by zero")
if op=="**":
    print("result",num1**num2)
if op=="%":
    print("result",(num1*100)/num2)