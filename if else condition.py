#a=10
#if a%2==0:
#    print("even number")
#else:
 #   print("odd number")

#age = int (input("enter your age:"))
#if age>=18:
 #   print("eligble")
#else:
 #   print("not eligble")

#a= 30
#b=40
#c=50
#if a>=b and a>=c:
 #   print("a is the largest number")
#elif b>=a and b>=c:
 #   print("b is the larget number")
#else:
 #   print("c is the largest number")

a =int(input("enter a value :"))
op =input("enter operation(+,-,*,/) :")
b =int(input("enter b value :"))
if op=="+":
    print("result:",a + b)
elif op=="-":
    print("result:",a - b)
elif op=="*":
    print("result", a * b)
elif op== "/":
    if b ==0:
        print("invalid")
    else:
        print("result:", a / b)
else:
    print("invalid")
