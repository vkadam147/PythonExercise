#9. Write a program that takes three numbers and prints the largest one using only conditional operators (no max() function).

a=10
b=20
c=20
if a>b and a>c:
    print(f"{a} is largest")

elif b>c:
    print(f"{b} is largest")

else:
    print(f"{c} is largest")

 