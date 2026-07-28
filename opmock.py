def add(num1,num2):
    return num1+num2
def sub(num1,num2):
    return num1-num2
def mul(num1,num2):
    return num1*num2
def div(num1,num2):
    return num1/num2
def exp(num1,num2):
    return num1**num2
def fdiv(num1,num2):
    return num1//num2
def rem(num1,num2):
    return num1%num2
while True:
    num1=int(input("Enter a number:"))
    num2=int(input("Enter a number:"))
    x=input("Which mathematical operation you want to perform(+,-,*,/,**,//,%):")
    if x=='+':
        b=add(num1,num2)
    elif x=='-':
        b=sub(num1,num2)
    elif x=='*':
        b=mul(num1,num2)
    elif x=='/':
        b=div(num1,num2)
    elif x=='**':
        b=exp(num1,num2)
    elif x=='//':
        b=fdiv(num1,num2)
    elif x=='%':
        b=rem(num1,num2)
    else:
        b=0
        print("Error.Please choose any one operation!!")
    print("The answer is:",b)
    c=input("Do you want to perform furthermore operations(y/n):")
    if c.lower()!='y':
        break
