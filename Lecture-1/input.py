name = input("Enter Name: ")
age = input("Enter Age: ")
gender = input("Enter Gender: ")
height = input("Enter Height (in feet): ")

print("Details: ")
print("Name:",name)
print("Age:",age)
print("Gender:",gender)
print("Height:",height,"ft")

print(f"Hi my name is {name}. I am {age} years old. My height is {height} feet. I am a {gender}.")
"""
Hi my name is <name>. I am <age> years old. My height is <height> feet. I am a <gender>.
"""


"""
sample input: 
Enter Name: Alex 
Enter Age: 13 
Enter Gender: Male 
Enter Height (in feet): 5.2

sample output: 
Details: 
Name: Alex 
Age: 13 
Gender: Male 
Height: 5.2 ft 
Hi my name is Alex. I am 13 years old. My height is 5.2 feet. I am a Male. 



or 

sample input: 
Alex 
13
Male 
5.2 

sample output: 
Enter Name: Alex 
Enter Age: 13 
Enter Gender: Male 
Enter Height (in feet): 5.2
Details: 
Name: Alex 
Age: 13 
Gender: Male 
Height: 5.2 ft 
Hi my name is Alex. I am 13 years old. My height is 5.2 feet. I am a Male. 

"""