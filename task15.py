'''
Task 15.
Write a program to input three numbers and print the largest among them.
'''

first_number = int(input("Enter first number: "))
second_number = int(input("Enter second number: "))
third_number = int(input("Enter third number: "))


if first_number == second_number and first_number == third_number:
    print("All numbers are equal")

elif first_number == second_number and first_number > third_number:
    print(f"{first_number} and {second_number} are equal and greatest is {first_number}")

elif first_number == third_number and first_number > second_number:
    print(f"{first_number} and {third_number} are equal and greatest is {first_number}")

elif second_number == third_number and second_number > first_number:
    print(f"{second_number} and {third_number} are equal and greatest is {second_number}")

elif first_number > second_number and first_number > third_number:
    print(f"{first_number} is the greatest")

elif second_number > first_number and second_number > third_number:
    print(f"{second_number} is the greatest")

else:
    print(f"{third_number} is the greatest")

'''
if first_number >= second_number and first_number >= third_number:
    print(f"{first_number} is greater than {second_number} and {third_number}")

elif second_number >= first_number and second_number >= third_number:
    print(f"{second_number} is greater than {first_number} and {third_number}")


#elif third_number > first_number and third_number > second_number:
 #   print(f"{third_number} is greater than {first_number} and {second_number}")
else:
    print(f"{third_number} is greater than {first_number} and {second_number}")
'''