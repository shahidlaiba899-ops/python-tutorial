#1 iteration wih loops
#there are two types of loops:for and while
# example1 for loop

for letters in "program":
     print("Current letters:", letters)
for x in "banana":
     print(x)

# break statement
fruits = ["apple", "banana" , "grapes"]
for x in fruits:
     print(x)
     if x =="banana":
        break
# loop using range()

# example 1
for i in range(1 , 100):
     print("Programmig is fun")
else:
     print("finally finished")

# example 2
for sum in range(0 , 8):
     print("range is :", sum)

# example 3
for x in range(3, 9 ,2):
     print(x)

# example 4
for i in range(2):
     print(i)
     print("go")

# example 5
language = "python"
for x in language:
     print(x)
else:
     print("")

     # example 6
# write a program to print first ten natural numbers
print("FIRST 10 NATURAL NUMBERS:")
for x in range(1 , 11):
     print(x)
else:
     print("Done!")
     
# example 7
# write a program to print first ten even numbers
print("FIRST 10 EVEN NUMBERS:")
for x in range(2,21,2):
     print(x)
else:
     print("Done!")

# example 8
# write a program to print first ten odd numbers
print("FIRST 10 ODD NUMBERS:")
for x in range(1,20,2):
     print(x)
else:
     print("Done!")

# example 9
#write a program to print table of a number accepted from user
num = int(input("Enter any number:"))
for i in range(1 , 11):
     print(num * i)
else:
     print("")
     
# example 10
# write a program to find factorial of number accepted from user
num = int(input("Enter any number:"))
f = 1
for i in range( 1 ,num + 1):
     f = f * i
     print("factorial is :", f)

#example 11
# write a program to sum of the digits of the number accepted from user
x = int(input("Enter any number:"))
y = int(input("Enter any number:"))
sum = x + y
print( "The sum is", sum)

# example 12
#Program to check whether a number is prime

# Get user input
num = int(input("Enter any number: "))

# Flag variable to track if the number is not prime
f = 0

# Handle the special cases for 0 and 1
if num == 0 or num == 1:
    f = 1

# Check for factors from 2 to num-1
for i in range(2, num):
    if num % i == 0:
        f = 1  # Found a factor, not a prime number
        break  # No need to check further

# Output the result
if f == 1:
    print("Number is not prime")
else:
    print("Number is prime")

# example 13
string = "hello,world!"
for char in string:
     print(char)
else:
     print("good bye!")

#example 14
for i in range(10):
     if i == 5:
          break
     print(i)

# while loop in pyhton

#example 1
count = 0
while count < 100:
     print("Error code")
     count = count + 1

#example 2
sum = 0
i = 1
while i < 10:
     sum = sum + 1
     i = i + 1
     print("Sum is :", sum)

#example 3
sum = 3
i = 4
while i < 15:
     sum = sum + i
     i = i +1
     print("sum is:" , sum)

#example 4
x = 1
while x < 3:
     print(x)
     x = x + 1
else:
     print("")

# exanple 5
number = 10
sum = 0
i = 0
while(i < number):
     sum = sum + 1
     i = i + 1
     print(sum)

# example 6
i = 1
while i < 6:
     print(i)
     i = i + 2

# example 7
i = 1
while i < 6:
     print(i)
     if i == 5:
          break
     i = i + 1

# example 8
i = 0
while i < 6:
     print(i)
     if i == 3:
          i = i + 1
          continue
     print(i)
     i = i + 1

# example 9
# write a program to print first 10 natural numbers using while loops
num = 2
while num <= 20:
     print(num)
     num = num + 2
else:
     print("")

# example 10
#  write a program to print first 10 odd numbers using while loops
num = 1
while num <= 19:
     print(num)
     num = num + 2
else:
     print("")

# example 11
# write a program to print first 10 natural numbres using while loops
num = 1
while num <= 10:
     print(num)
     num = num + 1
else:
     print("")

# example 12
# write a program to print first 10 whole numbres using while loops
num = 0
while num <= 9:
     print(num)
     num = num + 1
else:
     print("")

# example 13
# write a program to print first 10 integers and their squares using while loop
num = 0
while num < 10:
    print("Number:", num, "Square:", num * num)
    num = num + 1
else:
     print("")

# example 14
#to add umbers
num1 = int(input("Enter any number:"))
num2 = int(input("Enter any number:"))
sum_of_digits = num1 + num2
print("Sum of digits is:" , sum_of_digits)

#example 15
#write a program to find the product of digits of number accepted fron the user
num1 = int(input("Enter any number:"))
r = 0
p = 1
while(num1 != 0): 
    r = num1 % 10
    p = p * r
    num1 = num1//10
print("Product of digitsb are:", p)

# NESTED IF 
num = int(input("Enter your number: "))

# outer if statement
if num % 2 == 0:
    # inner if statement
    if num % 3 == 0:
        print("The number is divisible by both 2 and 3")
    else:
        print("The number is divisible by 2 but not by 3")
else:
    print("The number is not divisible by 2")


# else if statement
x = 2
if x > 2:
     print("x is greater than 2")
elif x == 2:
     print("x is equal to 2")
else:
     print("x is less than 2")

print("IN PYTHON THERE ARE FOUR FORMS OF IF ELSE IF ELSE STATEMENT")
#if statement
#if else statement
#if elif else statement
# nestedif statement

# if statement
age = int(input("Enter your age: "))
if age > 18:
     print("you can apply")

print("spread skills but kills")

#if else statement
age = int(input("Enter your age: "))
if age > 18:
     print("you can apply")
else:
     print("spread skills but kills")

# if elif else statement

handsome = True
good_salary = True

if handsome and good_salary:
    print("you will marry")

elif not handsome and good_salary:
    print("marry with beautiful")

elif handsome and not good_salary:
    print("with a good girl")

else:
    print("you will remain bachelor kiki")

# nested if statement
age = 17
own_car = "false"

# outer if statement
if age >= 20:
    # inner if statement
    if own_car == "true":
        print("hardwork and success")
    else:
        print("drive your car")
else:
    print("not match")



