a=int(input("enter first no :-"))
b=int(input("enter the second number"))
c=input("enter the sign =add, sub, mul,div,mod, :- ")
if c=="add":
    result=a+b
    print(result)
elif c=="sub":
    result=a-b
    print(result)
elif c=="mul":
    result=a*b
    print(result)
elif c=="div":
    if b==0:
        print("invalid and error zero not allowed")
    else :
     result=(a/b)
    print(result)
elif c=="mod":
    if b==0:
       print("indalid operation zero not possiable enter right value")
    else :
     result=a%b
    print(result)
