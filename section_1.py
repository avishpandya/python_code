#section 1 consist of basic & input/output python concepts

# Hello World
print("hello, world")

#Add two numbers
a= float(input("enter a first number : "))
b = float(input("enter a second number : "))
print("sum :",a+b)

#Basic Arithmeic Operations
a,b = 5,10
print("add ",a+b,"sub ",a-b,"mul ",a*b,)
print("div ",a/b,"floor ",a//b,"mod ",a%b,"pow ",a**b)

#Swap two numbers
a,b = 5,10
a,b = b,a
print(f"a = {a}, b = {b}")

#area of triangle
base = float(input("base : "))
height = float(input("Height : "))
print("area = ",0.5*base*height)

#area of circle
radius = float(input("radius : "))
area = 3.14*radius*radius
print("area of circle : ",area)

#celsius to fahrenheit
celsius = float(input("enter celcius : "))
fahrenheit = (celsius*9/5)+32
print("fahrenheit : ",fahrenheit)

#km to miles
km = float (input("enter km : "))
miles = km*0.621371
print("miles : ",miles)

#simple interest
p,r,t = 10000,5,2
si = (p*r*t)/100
print("simple interest : ",si)

#compound interest
p,r,t = 10000,5,2
ci = p*(pow((1+r/100),t))
print("compound interest : ",ci)    

#square root of number
import math
num = float(input("enter a number : "))
sqrt = math.sqrt(num)
print("square root : ",sqrt)

#cube root of number
num = float(input("enter a number : "))
cbrt = num**(1/3)
print("cube root : ",cbrt)

# quotient and remainder
a,b = 17,5
quotient = a//b
remainder = a%b
print("quotient : ",quotient,"remainder : ",remainder)

# genrate random number
import random
rand_num = random.randint(1,100)
print("random number : ",rand_num)