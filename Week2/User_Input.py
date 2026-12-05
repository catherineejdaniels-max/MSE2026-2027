#Ask the user for their first name and last name
full_name = input("Please enter your first name and last name (space inbetween): ")

#use find to locate the space between the first and last name
space_index = full_name.find(" ")

#use string slicing to extract the first name and last name
first_name = full_name[:space_index]
last_name = full_name[space_index + 1:]

#use caplitialisation on each name to ensure the first letter is capitalised
first_name = first_name.capitalize()
last_name = last_name.capitalize()
print("Hi " + first_name + " " + last_name + "!")