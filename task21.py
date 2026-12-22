'''
Task 21.
Write a program to check whether a given year is a century year
(year ends with 00).

'''

century_year = input("Please enter century year: ")

if century_year.isdigit():

    century_year = int(century_year)

    if century_year == 0:
        print("Year cannot be zero. Please enter valid year")

    elif century_year % 100 == 0:
        print(f"{century_year} is century year")

    else:
        print("it is not century year")

else:
    print("Please enter valid year")