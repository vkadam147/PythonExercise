# 5. Write a program to swap two numbers without using a third variable (use bitwise XOR).

a=20
b=30
c=b
b=a
a=c

print(a,b)

a=20
b=30
a=a+b
b=a-b
a=a-b

print(a,b)

a=100
b=200
a,b=b,a
print(a,b)

a=10
b=20
a=a*b
b=a//b
a=a//b
print(a,b)