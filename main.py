def ex1(num):
    while num !=0:
        n = int(input("Enter number :" ))
        if 90 <= n <= 100:
            print("A")
        elif 80 <= n <= 89:
            print("B")
        elif 70 <= n <= 79:
            print("C")
        elif 60 <= n <= 69:
            print("D")
        else:
            print("F")
        num=num-1
#ex1(10)
import math

def calculate_volume_of_sphere(radius):
    return (4/3) * math.pi * radius**3

def calculate_surface_area_of_sphere(radius):
    return 4 * math.pi * radius**2

def radian():
    radii = [1, 2, 3, 4.5]
    for r in radii:
        volume = calculate_volume_of_sphere(r)
        surface_area = calculate_surface_area_of_sphere(r)
        print(f"Radius: {r}")
        print(f"Volume: {volume:.2f}")
        print(f"Surface Area: {surface_area:.2f}")
        print("---")

def calculater():

    choice=int(input("Enter choice : \n Addition (number 1) \n Subtraction (number 2) \n Multiplication (number 3) \n Division (number 4) \n Then repeatedly perform calculations until the user chooses to exit (number 5)."))
    while choice !=5 :
        if choice == 1:
            add()
        elif choice == 2:
            Subtraction()
        elif choice == 3:
            Multiplication()
        elif choice == 4:
            div()
        elif choice == 5 :
            break
        choice = int(input("Enter choice : \n Addition (number 1) \n Subtraction (number 2) \n Multiplication (number 3) \n Division (number 4) \n Then repeatedly perform calculations until the user chooses to exit (number 5)."))


def add():
    number1=int(input("Enter The first number  :"))
    number2=int(input("Enter The socond number :"))
    print(f"The sum of {number1} and {number2} is: {number1 + number2}")

def Subtraction():
    number1=int(input("Enter The first number  :"))
    number2=int(input("Enter The socond number :"))
    print(f"The sub of {number1} and {number2} is: {number1 - number2}")

def Multiplication():
    number1=int(input("Enter The first number  :"))
    number2=int(input("Enter The socond number :"))
    print(f"The Multiplication of {number1} and {number2} is: {number1 * number2}")

def div():
    number1=int(input("Enter The first number  :"))
    number2=int(input("Enter The socond number :"))
    if number2 != 0:
        print(f"The Multiplication of {number1} and {number2} is: {number1 / number2}")
    else:
        print(f"The division of {number1} and {number2} is not possible")
calculater()