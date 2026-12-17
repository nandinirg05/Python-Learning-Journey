#Task 1: Write a program to check whether a number is positive or negative.

#Task 2: Write a program to check whether a person is eligible to vote (age 18 or above).

#Task 3: Write a program to print:
#- Marks 90 or above → Grade A
#- Marks 70 or above → Grade B
#- Marks 50 or above → Grade C
#- Otherwise → Fail


#solution 1:
num = int(input("enter a num:"))
if num > 0:
    print("positive")
else:
        print("negative")

#solution 2
age = int(input("enter the age:"))
if age >= 18:
    print("eligible")
else:
    print("not eligible")

#solution3
marks = int(input("enter the marks:"))
if marks >= 90:
    print("grade A")
elif marks >= 70:
    print("grade B")
elif marks >= 50:
    print("grade C")
else:
    print("fail")