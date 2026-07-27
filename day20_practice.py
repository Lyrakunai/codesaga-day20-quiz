# ==========================================
# Codesaga Day 20
# Quiz Day - Review & Reflection
# ==========================================


# ------------------------------------------
# Program 1 : Nested if
# ------------------------------------------
x = 5

if x > 2:
    if x < 10:
        print("A")
    else:
        print("B")
else:
    print("C")



# ------------------------------------------
# Program 2 : Truthy & Falsy
# ------------------------------------------
x = 0

if x:
    print("Yes")
else:
    print("No")



# ------------------------------------------
# Program 3 : if - elif - else
# ------------------------------------------
x = 7

if x % 2 == 0:
    print("Even")
elif x % 3 == 0:
    print("Divisible by 3")
else:
    print("None")



# ------------------------------------------
# Program 4 : Independent if Statements
# ------------------------------------------
x = 10

if x > 5:
    print("A")

if x > 8:
    print("B")
else:
    print("C")



# ------------------------------------------
# Program 5 : Truthy Number
# ------------------------------------------
x = -3

if x > 0:
    print("Positive")
elif x:
    print("Non-zero")
else:
    print("Zero")



# ------------------------------------------
# Program 6 : AND Operator
# ------------------------------------------
x = 5

if x > 2 and x < 10:
    print("Yes")
else:
    print("No")



# ------------------------------------------
# Program 7 : NOT Operator
# ------------------------------------------
x = 5

if not (x > 3):
    print("A")
else:
    print("B")



# ------------------------------------------
# Program 8 : Logical AND
# ------------------------------------------
x = 0
y = 10

if x and y:
    print("Both are True")
else:
    print("At least one value is False")



# ------------------------------------------
# Program 9 : if - elif Chain
# ------------------------------------------
x = 4

if x > 2:
    print("A")
elif x > 3:
    print("B")
else:
    print("C")



# ------------------------------------------
# Program 10 : Nested if
# ------------------------------------------
x = 6

if x % 2 == 0:
    if x % 3 == 0:
        print("Divisible by 2 and 3")
    else:
        print("Only Divisible by 2")
else:
    print("Not Even")



# ------------------------------------------
# Program 11 : Truth Check vs Comparison
# ------------------------------------------
x = None

if x:
    print("A")

if x != 0:
    print("B")



# ------------------------------------------
# Program 12 : Mini Challenge
# ------------------------------------------
x = 4

if x % 2 == 0:
    if x > 5:
        print("Big Even")
    else:
        print("Small Even")
else:
    print("Odd")