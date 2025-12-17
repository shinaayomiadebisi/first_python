# Variable = A container for a value (string, integer, float, boolean)
#            A variable behaves as if it was the value it contains

#Strings
first_name = "Shina"
food = "Pizza"
email = "lateef718@gmail.com"

print(f"Hello {first_name}")
print(f"You like {food}")
print(f"Your email is {email}")

#Integers
age = 25
quantity = 3
number_of_students = 30

print(f"You are {age} years old")
print(f"You are buying {quantity} items")

# Float
price = 10.99
gpa = 4.78
distance = 5.5

print(f"The price is {price}")
print(f"Your gpa is: {gpa}")
print(f"You ran {distance}km")

# Boolean
is_student = True
for_sale = False
is_online = True

print(f"Are you a student?: {is_student}")

if is_student:
  print("You are a student")
else:
  print("You are NOT a student")