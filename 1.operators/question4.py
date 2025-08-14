# a program to check if a person is eligible to vote:
#  - Age must be 18 or above
#  - Must be a citizen of a certain country
#  (Use logical operators and, or, not)

age=int(input("enter your age "))

if age>=18 and age<90:
    print("eligible for vote")

else:
    print("not eligible for vote")

