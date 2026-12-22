'''
Task 9.
Write a program to validate whether an email ends with '@gmail.com'.
'''




email = input("Please enter your email address: ")

if email.endswith("@gmail.com") and len(email) > len("gmail.com") and email.count("@") == 1 and "" not in email:
    print(f"{email} is valid")
else:
    print(f"{email} is not valid")