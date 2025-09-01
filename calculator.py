#importing modules
import addition
import subtraction
import multiplication
import division
import modulus

#operations
operations = (
    "1. addition"
    "2. subtraction"
    "3. multiplication"
    "4. division"
    "5. modulus"
    "6. Exit"

)




if __name__ == "__main__":
    print(*operations)
    while True:
        choice = int(input("enter a number in (1-6): "))
        if choice == 1:
            a,b = map(int,input("please enter two numbers with space: ").split())
            res = addition.add(a,b)
            print("sum of two numbers:",res)
        elif(choice == 2):
            a,b = map(int,input("please enter two numbers with space: ").split())
            res = subtraction.subtraction(a,b)
            print("subtraction of two numbers:",res)
        elif(choice == 3):
            a,b = map(int,input("please enter two numbers with space: ").split())
            res = multiplication.multiplication(a,b)
            print("multiplication of two numbers:",res)
        elif(choice == 4):
            a,b = map(int,input("please enter two numbers with space: ").split())
            res = division.division(a,b)
            print("division of two numbers:",res)
        elif(choice == 5):
            a,b = map(int,input("please enter two numbers with space: ").split())
            res = modulus.modulus(a,b)
            print("modulus of two numbers:",res)
        elif(choice == 6):
            print("you are exited from calculator")
        else:
            print("please enter a number in (1-6):")

