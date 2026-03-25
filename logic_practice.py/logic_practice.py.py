
#Gideon Fry
#3/24/26

age = int(input("Enter your age:"))
if age >= 18:
 print("You are eligible to vote.")
else:
 print("You are not eligible to vote.")


num1 = float(input("Enter your first number:"))
num2 = float(input("Enter your second number:"))   
print(f"{num1}=={num2}: {num1 == num2}")
print(f"{num1} != {num2}: {num1 != num2}")
print(f"{num1} > {num2}: {num1 > num2}")
print(f"{num1} < {num2}: {num1 < num2}")
print(f"{num1} >= {num2}: {num1 >= num2}")
print(f"{num1} <= {num2}: {num1 <= num2}")

score = float(input("Enter your test score:"))
attend = float(input("Enter your attendance percentage:"))
if score >= 70 and attend >= 80:
        print("You passed the class!!!")
else:
    print("No pass... :(")

has_id = input("Do you have a student ID? (yes/no): ").lower()
has_card = input("Do you have a library card? (yes/no: ").lower()
if has_id == "yes" or has_card == "yes":
     print ("You may enter the library")
else:
     print("Access denied. Better luck next time!")

gpa = float(input("Enter your GPA:"))
volunteer_hours = int(input("Enter your volunteer hours:"))
leadership = input("Do you currently hold a leadership role? (yes/no): ").lower()
if gpa >= 3.5 and (volunteer_hours >= 50 or leadership == yes):
    print("You qualify for the scholarship!")
else:
    print("Not a chance buddy.")
