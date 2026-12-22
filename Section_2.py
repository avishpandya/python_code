# Control flow & Looping
#Even or odd
num = int(input("enter a number : "))
if num%2 == 0:
    print("even")
else:
    print("odd")
    
    
 #largest of three numbers
    a,b,c = 5,8,9
    if a>b and a>c:
        print("a is largest")
    elif b>c:
        print("b is largest")
    else:
        print("c is largest")
# check number is positive, negative or zero
num = float(input("enter a number : "))
if num>0:
    print("positive")
elif num<0:
    print("negative")
else:
    print("zero")