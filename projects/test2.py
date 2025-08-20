import time
import math

#name = "Mbi"
#print(type(name))
#print("Hello "+name)
age = 21
age = age+1
#str(age) converts the integer to a string
print("Hello your age is:"+str(age))
#type() returns the data type of a variable
print(type(age))
#boolean only has two values True or False
human = True
print(type(human))
print(human)
#multiple assignment
name, age ,human = "Mbi", 21, True
#if they all have the same value
  #name = age = human = "Mbi"
print(len(name))
#find("b") returns the index of the letter b
print(name.find("b"))
#only capitalizes the first letter
print(name.capitalize())
 #how to reverse a string
print(name[::-1])
#how to replace a letter in a string
print(name.replace("b","p"))

website = "www.google.com"
website2 = "www.facebook.com"

slice = slice(4,-4)
print(website[slice])
print(website2[slice])

#if statements
age = int(input("Enter your age:"))

if age >= 18:
    print("You are an adult")

elif age < 0:
    print("you are not born ")
else:
        print("You are a minor")

#logical operators
#and, or, not
temp =input("Enter the temperature:")
temp = int(temp)
 

if temp >= 0 and temp <= 30:
    print("The temperature is normal")
    print("You can go out")
elif temp < 0 or temp > 30:
    print("The temperature is not normal")
    print("Stay inside")
    #to not allow the user to input a negative number
elif not(temp >= 0 and temp <= 30):
        print("The temperature is not normal")
        print("Stay inside")
else:
    print("Invalid input")
#while loops
#while loops are used to execute a block of code multiple times
name = ""
while len(name) == 0:
    name = input("Enter your name:")
    print("Hello "+name)
    #to stop the loop
#another to do this is
while True:
    name = input("Enter your name:")
    if len(name) != 0:
        break
    print("Hello "+name)

#for loops
#value = int(input("Enter a number:"))
#for i in range(0,value):
    #print(i, end=" ")

for seconds in range(10,0,-1):
    print(seconds)
    time.sleep(1)
print("Happy New Year")


#nested loops
#nested loops are loops inside loops
rows = int(input("Enter the number of rows:"))
columns = int(input("Enter the number of columns:"))
symbol = input("Enter the symbol to use:")
for i in range(rows):
    for j in range(columns):
        print(symbol, end="")
    print()
     
#loop control staeements
#break, continue, pass
#while True:
    #name = input("Enter your name:")
    #if len(name) != 0:
        #break statementbreaks out of the loop
phone_number = "123-456-7890"
for i in phone_number:
    if i == "-":
        continue
    print(i, end="")
    #pass does nothing and acts as a placeholder
    while True:
        pass
          
#lists
food = ["rice",
        "beans",
        "garri",
        "yam"
        ]
food.append("apple")
for x in food:
    print(x)
#to replace an item in a list  
food[0] = "bread"
print(food)

#2 dimentional lists
drinks = ["coffee", "tea", "water"]
dinner = ["rice", "beans", "garri"]
dessert = ["cake", "ice cream"]

food = [drinks, dinner, dessert]
print(food)
#to accesss specific lists
#to access coffee
print(food[0][0])


#tupples are collection which is orderd and unchangeable used to group other related data
student = ("Mbi", 21,"Male")

print(student.count("Mbi"))
print(student.index("Male"))

for x in student:
    print(x)
     
#sets
#sets are unordered and unindexed
#sets are used to store multiple items in a single variable
#sets are written with curly brackets
utensiles = {"fork", "spoon", "knife"}
dishes = {"plate", "bowl", "cup"}
for x in utensiles:
    print(x)
#to check if an item is in a set   
print("fork" in utensiles)
#to add an item to a set    
utensiles.add("napkin")
utensiles.remove("fork")
print(utensiles)

n = input("enter a utensil:")
if n in utensiles:
    utensiles.remove(n)
else:
    utensiles.add(n)
    print(utensiles)
print(utensiles.difference(dishes))

#dictionary
#dictionary is a collection which is unordered, changeable and indexed
capitals = {'USA':'Washington DC',
            'Nigeria':'Abuja',
            'Ghana':'Accra'
            }
print(capitals['Nigeria'])
capitals['Kenya'] = 'Nairobi'
print(capitals)

n = input("Enter a country:")
t = input("Enter the capital:")
capitals[n] = t
print(capitals)