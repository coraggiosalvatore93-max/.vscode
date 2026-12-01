print("I'll be a champion!")
myDict = {"name":"Salvatore", 
          "age":"33", "country":"Italy"}
print(myDict)
for x in myDict:
    print(x)
print(myDict["age"])
myDict["country"] = "Portugal"
print(myDict)
x = myDict.get("name")
print(x)
x = 20
y = 50
if x < y:
    print("x is less then y")
elif x > y:
    print("x is greater then y")
else:
    print("do nothing")
a = 3
b = 5
print("yes") if a < b else print("no")
a = 10
b = 20
greater = a if a > b else b
print("greater is", greater)
a = 5
b = 5
print("a") if a > b else print("b") if a == b else print("=")
myName = ""
result = myName if myName else "Joao"
print("Welcome,", result)
a = 5
b = 2
c = 6
if a > b and c > b:
    print("both of questions are true")
if a > b or b > c:
    print("At least one condition is true")
if not a < b:
    print("That is wrong, because 'a' is greater then 'b'")
age = 33
am_teen = False
am_adult = True
if age < 18 or age > 60 and not am_teen or am_adult:
    print("I'm an adult")
goal = 90
validation = True
if goal > 80:
    if validation:
        print("He has got the goal and has been validated")
a = 1
b = 2
if a < b:
    pass
score = 90
if score < 100:
    pass
print("score denied")
number = 15
match number:
    case 1:
        print("number is 1")
    case 2:
        print("number is 2")
    case 3:
        print("number is 3")
    case 4:
        print("number is 4")
    case 5:
        print("number is 5")
    case 6:
        print("number is 6")
    case 7:
        print("number is 7")
    case 8:
        print("number is 8")
    case 9:
        print("number is 9")
    case 10:
        print("number is 10")
    case 11:
        print("number is 11")
    case 12:
        print("number is 12")
    case _:
        print("number is not in the range of 1 to 12")
    
number = 3
match number:
    case 1 | 2 | 3 | 4 | 5:
      print("'5' is my lucky number")
    case 6 | 7:
      print("Today isn't my lucky day")
month = 5
match month:
    case 1 | 2 | 3 if month == 3:
        print("March")
    case 4 | 5 if month == 5:
        print("May")
i = 1
while i < 6:
    print(i)
    i += 1
i = 1
while 1 < 10:
    print(i)
    if i == 5:
        break
    i += 1
i = 0
while i < 10:
    i += 1
    if i == 7:
        continue
    print(i)
i = 1
while i < 6:
    print(i)
    i += 1
else:
    print("i is no longer less than 6")
    fruits = ["apple", "banana", "cherry"]
    for x in fruits:
        print(x)
    for x in "Salvatore":
        print(x)
    fruits = ["apple", "banana", "cherry"]
    for x in fruits:
        print(x)
        if x == "banana":
            break
    for x in fruits:
        if x == "banana":
            continue
        print(x)
    for x in range(6):
        print(x)
    for x in range(1):
        print(x)
    for x in range(2,6):
        print(x)
    for x in range(2, 30, 3):
        print(x)
    for x in range(6):
        print(x)
    else:
        print("Finally finished!")
    for x in range(6):
        if x == 3: break
        print(x)
    else:
        print("Finally finished!")
    adj = ["red", "big", "tasty"]
    fruits = ["apple", "banana", "cherry"]
    for x in adj:
        for y in fruits:
            print(x, y)
    for x in [0, 1, 2]:
        pass  # without this 'pass' statement, you will get an error
    def my_function():
        print("Hello from my Keyboard!")
    my_function()
    my_function()
    temp1 = 77
    celsius = (temp1 - 32) * 5/9
    print("Temperature in Celsius is", celsius)

    temp2 = 95
    celsius = (temp2 - 32) * 5/9
    print("Temperature in Celsius is", celsius)

    temp3 = 50
    celsius = (temp3 - 32) * 5/9
    print("Temperature in Celsius is", celsius)

    def fahrenheit_to_celsius(fahrenheit):
        return (fahrenheit - 32) * 5/9

    print("Temperature in Celsius is", fahrenheit_to_celsius(77))
    print("Temperature in Celsius is", fahrenheit_to_celsius(95))
    print("Temperature in Celsius is", fahrenheit_to_celsius(50))
    def get_greeting():
        return "Hello from a function"
    message = get_greeting()
    print(message)
    def get_greeting():
        return "Hello from a function"
    print(get_greeting())
    def get_greeting():
        print(get_greeting())
    def my_function():
        pass
    def my_function(fname):
        print(fname + " Coraggio")
    my_function("Salvatore")
    my_function("Carmine")
    my_function("Massimiliano")
    def my_funtion(name): # that is a parameter
        print("Hello, " + name) 
    my_funtion("Salvatore") # that is an argument
    def my_function(fname, lname):
        print(fname + " " + lname)
    my_function("Salvatore", "Coraggio")
    def my_function(name = "friend"):
        print("Hello, " + name)
    my_function("Salvatore")
    my_function("Giuseppe")
    my_function()
    my_function("Antonio")
    def my_function(country = "Italy"):
        print("I am from " + country)
    my_function("Portugal")
    my_function("Spain")
    my_function()
    my_function("Greece")
    def my_funtion(animal, name):
        print("I have a " + animal + " and his name is " + name)
        print("My " + animal + "'s name is " + name)
    my_funtion(animal = "dog", name = "Rex")
    def my_funtion(food, food2):
        print("I like " + food + ",")
        print("and also, I like " + food2)
    my_funtion("rice", "meat")
    def my_function(fruits):
        for fruit in fruits:
            print(fruit)
    my_fruits = ["apple", "banana", "cherry"]
    my_function(my_fruits)
    def my_function(person):
        print("Name: " + person["name"])
        print("Age: " + person["age"])
    my_person = {"name": "Salvatore", "age": "33"}
    my_function(my_person)
    def my_function(x, y):
        return x + y
    result = my_function(5,3)
    print(result)
    def my_function():
        return ["apple", "banana", "cherry"] #returns a list
    fruits = my_function()
    print(fruits)
    print(fruits[0])
    print(fruits[1])
    print(fruits[2])
    def my_function():
        return ("apple", "banana", "cherry")  #returns a tuple
    fruits = my_function()
    print(fruits)
    print(fruits[0])
    print(fruits[1])
    print(fruits[2])
    def my_function(name, /): #that simbol '/', is used to specify a function can have only positional arguments
      print("Hello,", name)
    my_function("Salvatore")
    def my_function(*, name): #that simbol '*', is used to specify a function can have only keyword arguments
        print("Hello,", name)
    my_function(name = "Salvatore")
    def my_function(a, b, /, *, c, d): #we can also use both positional and keyword arguments in the same function 
        return a + b + c + d
    result = my_function(1, 2, c = 3, d = 4)
    print(result)

    