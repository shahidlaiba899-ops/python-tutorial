print("NESTED LOOP")
# there are two types of nested loops
# 1- nested for loops  2- nested while loops

# example 01
for i in range(2):
    print(i)
    for j in range(10,13):

        print(j)

# example 02
x = [1,2]
y = [4,5]

for i in x:
    for j in y:

        print(i, j)

# example 03
print("Write a program to print the table using pyhton nested loops 2-10")

#runnig outer loops for 2-10
for i in range(2,11):
    #printing inside the outer loop
    #runnig inner loop fron 1-10
    for j in range(1,11):
        #printing inside the inner loop

        print(i, "*", j, "=", i*j)

# example 03
print("Write a program to print factorial result using pyhton nested loops 2-10")

# Loop through the numbers from 2 to 10
for i in range(2, 11):
    # Initialize factorial for each number
    factorial = 1
    # Inner loop to calculate the factorial
    for j in range(1, i + 1):
        factorial = factorial * j
    # Print the factorial
    print("The factorial of", i, "is", factorial)

 # example 4
 # write question ord three times
number = [1 , 2, 3]
answer = ["what", "when" , "how"]
for i in number:
    print(i)
    for j in answer:
        print(j)

# example 5
 # print("print the following output")
 #print("1 22 333 4444")
for i in range(1, 5):        # Outer loop: i goes from 1 to 4
    for j in range(i):       # Inner loop: j goes from 0 to i-1
        print(i, end="")     # Print the value of i, without a newline
    print("")                  # Print a newline after each row

# example 6
print(" Star Pattern ") 
##Use nested for loops to print a right-angled triangle pattern with * symbols.
for i in range(1, 10):        # Outer loop runs from 1 to 9
    for j in range(i):        # Inner loop runs i times
        print("*", end="")    # Print "*" without newline
    print("")                 # After each row, print newline

# example 7
print(" Reverse Number Pattern")
for i in range(4 , 0 , -1):
    for j in range(i):
        print(i , end="")
    print() # change the line

# example 8
print("Right-Aligned Star Pattern")
for i in range(1, 5):  # Outer loop runs from 1 to 4
    # Print spaces first to shift the stars to the right
    print(" " * (4 - i) + "*" * i)

# example 9
print("Centered Pyramid Pattern")
rows = 5
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))
#Let’s say rows = 5. The pyramid will have 5 rows.

#The outer loop (for i in range(1, rows + 1)) controls the row number.

#" " * (rows - i) adds spaces in front to center the stars.

#"*" * (2 * i - 1) prints an odd number of stars:
#1, 3, 5, 7, 9 to form the pyramid.

# example 10 (Reverse Centered Pyramid Pattern)
print("Reverse Centered Pyramid Pattern")
rows = 5
for i in range(rows, 0, -1):
    print(" " * (rows - i) + "*" * (2 * i - 1)) # g" * (rows- i) for gaps and "*" * (2 * i -1) for stars print ag=fter multipkicatio the iterattion "i"

# example 11(Full Diamond Pattern)
print("Diamond Star Pattern")
rows = 5

# Top half (including middle line)
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))

# Bottom half
for i in range(rows - 1, 0, -1):
    print(" " * (rows - i) + "*" * (2 * i - 1))

# example 12(Number Pyramid Pattern)
print("Number Pyramid Pattern")
rows = 5
for i in range(1, rows + 1):                        # Controls rows (1 to 5)
    print(" " * (rows - i), end="")                 # Leading spaces for centering
    for j in range(1, i + 1):                       # Numbers from 1 to i
        print(j, end=" ")                           # Print numbers with space
    print()                                         # Newline after each row

#example 13
print("Inverted Right-Aligned Triangle")
for i in range(5, 0, -1):
    print(" " * (5 - i) + "*" * i)
#Loop starts from i = 4 down to 1.

#" " * (4 - i) adds increasing spaces to shift stars to the right.

#"*" * i prints decreasing number of stars.
#i	Spaces	Stars	Output
#4	0	4	****
#3	1	3	***
#2	2	2	**
#	3	1	*
# example 14(break)
for letters in "python":
    if letters == "t":
        break
    print("Current letter:" , letters)

#example 15(continue)
for var in "string":
    if var == "r":
        continue
    print(var)

#example 16(continue stat in nested loop)
for i in range(2, 4):
    for j in range(1, 11):
        if i ==j:
            continue
        print(i , "*" , j , "=" , i * j)
    print()
    
print("NESTED  WHILE LOOP")
# Example 1
i = 1
while i < 4:
    j = 1
    while j < 3:
        print("i =", i, "j =", j)
        j += 1  # Increment j to avoid infinite loop
    i += 1      # Increment i to eventually end outer loop
print()

#example 2
i = 1
while i < 5:
    j = 1
    while j < 6:
         print("i =", i, "j =", j)
         j +=2 
    i +=2
print()

# example 3
i = 2
while i <=10:
    j = 1
    while j <=10:
        print(i ,"*" , j , "=" , i * j)
        j +=1
    i +=1

# example 4(write a program tp 2 -10 factorial that uses nested while loop)
i = 2
while i <= 10:
    factorial = 1
    j = 1
    while j <= i:
        factorial = factorial * j
        j += 1
    print("The factorial of", i, "is", factorial)
    i += 1
print()

#example 5 (user controlled nested loop)
choice = "y"
while choice == "y" or choice == "Y":
    tno = int(input("Enter your number: "))
    times = 1
    while times < 11:
        print(tno, "x", times, "=", tno * times)
        times += 1
    choice = input("Do you want to continue? (y/n): ")

#example 6 (break stat in nested while loop)
var = 10
while var >= 0:
    var = var - 1
    if var == 9:
        break
    print("Current value:" , var)

#example 7 (continue) stat in nested while loop)
var = 10
while var >= 0:
    var = var - 1
    if var == 5:
        continue
        print("Current variable:" , var)
    print("completed")

# example 8
sum = 0
number = 0
while number < 20:
    number += 1            # increment number by 1
    sum += number          # add number to sum
    if sum >= 100:
        break
    print("The number is:", number)
    print("The sum is:", sum)

# example 9 (using nested while loop)
print(" Inverted Right-Angled Triangle of Stars")
i = 5
while i >= 1:
    j = 1
    while j <= i:
        print("*", end="")
        j += 1
    print("")
    i -= 1

# example 10
# i = 5
#j = 2, loop runs while j <= 5 → prints 4 stars (j = 2, 3, 4, 5)
#Output: ****
#🔹 i = 4
#j = 2, loop runs while j <= 4 → prints 3 stars (j = 2, 3, 4)
#Output: ***
#🔹 i = 3
#j = 2, loop runs while j <= 3 → prints 2 stars (j = 2, 3)
# Output: **
#🔹 i = 2
#j = 2, loop runs while j <= 2 → prints 1 star (j = 2)
#Output: *
#🔹 i = 1
#j = 2, but 2 > 1, so inner loop doesn't run
#output: (empty line)
i = 5
while i >= 1:
    j = 2 
    while j <= i:
        print("*", end="")
        j += 1
    print("")
    i -= 1

# example 11
i = 10
while i >= 1:
    j = 1
    while j <= i:
        print("*" , end ="")
        j +=1
    i -= 1

# example 12
rows = 5
i = 1
num = 1
while i <= rows:
    j = 1
    while j <= i:
        print(num, end=" ")
        num += 1
        j += 1
    print("")
    i += 1

# example 12(Right-Angled Triangle)
print("Right-Angled Triangle")
rows = 5
i = 1
while i <= rows:
    j = 1
    while j <= i:
        print("*", end="")
        j += 1
    print()
    i += 1

# example 13 (Inverted Right-Angled Triangle)
print("Inverted Right-Angled Triangle")
# Heading: Inverted Right-Angled Triangle using nested while loops

rows = 5  # Total number of rows
i = rows  # Start from the largest row

while i >= 1:
    j = 1
    while j <= i:
        print("*", end="")  # Print stars in the same line
        j += 1
    print()  # Move to the next line after each row
    i -= 1   # Decrease the row count

# example 14 (floyd number pattern)
rows = 4
num = 1
i = 1

while i <= rows:
    j = 1
    while j <= 1:
        print(num , end="")
        num += 1
        j += 1
        print()
    i += 1

# example 15 (defining functios)
print("Defining funcions")                             
def greet():
    """This function prints a simple greeting."""
    print("Hello, Python!")

# Call the function
greet()
# 🔹 Explanation:
# def greet(): → Defines a function named greet.

# """This function prints a simple greeting.""" → This is a docstring (a description of what the function does).

# print("Hello, Python!") → The function's action: printing a greeting.

# greet() → Function call: runs the function and prints the greeting.

# example 16
def greet_name(name):
    """This function greets a specific person."""
    print(f"Hello, {name}!")

# Call the function with an argument
greet_name("Alice")
greet_name("Bob")


# example 17(Take input from the user)
def greet_name(name):
    """This function greets a specific person."""
    print(f"Hello, {name}!")

# Take input from user
user_name = input("Enter your name: ")
greet_name(user_name)


# example 18(Default parameter value)
def greet_name(name="Friend"):
    """This function greets someone, default is 'Friend'."""
    print(f"Hello, {name}!")

greet_name()           # uses default
greet_name("Zara")     # uses provided name


# example 19(Greet multiple people using a list and a loop)
def greet_name(name):
    """greets a person by name"""
    print(f"Hello , {name}!")
# list of names
names = ['laiba' ,' Ali' , 'Zara' , 'Aqsa']
for persons in names:
    greet_name(persons)









