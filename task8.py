'''
Task 8.
Write a program to check whether a
string entered by the user is a palindrome (same forward and backward).
'''

import re

print("This program checks whether a string is a palindrome or not.")
print("But remember, it ignores spaces, punctuation, and capitalization.")

user = input("Please enter a words to check whether it is palindrome : ").lower().strip()


user = re.sub(r'[^a-zA-Z0-9]', '', user)

if not user:
    print("Please enter some English letters or numbers")

elif user == user[::-1]:
    print(f"{user} is a palindrome")
    
else:
    print(f"{user} is not a palindrome")