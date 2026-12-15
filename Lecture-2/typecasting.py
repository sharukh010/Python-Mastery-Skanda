# converting one data type to the other data type is called typecasting (typecovnersion)
"""
int -> integer 
str -> string 
float -> float 
bool -> boolean 

int(value) 
value should be integer compatable 
i.e, it should be converted to int 
ex: int("100")-> converted 
int("hello")-> no 
int("4.5")-> no 
"""
name = input("Name: ") #no conversion 
age = int(input("Age: "))
"""
Age: 15 
int(input("Age: "))->int("15")->15 
"""
# 5.4, 5.6 
height = float(input("Height: "))

print(f"name: {type(name)}")
print(f"age: {type(age)}")
print(f"height: {type(height)}")