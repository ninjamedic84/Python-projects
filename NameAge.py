#ask the user for their name
name = input('What is your name?')

#ask the user for their age
age = int(input('How old are you?'))

#gets the current year
from datetime import datetime
current_year = datetime.now().year

#calculates the user's birth year
birth_year = current_year - age

#displays the result
print(f'Hello {name}! You were born in {birth_year}.')

#allows user to see their birth year
input("Press Enter to exit.")
