print("Question no 03")
import random

# Generate 6 random numbers between 1-10
random_numbers = [random.randint(1, 10) for _ in range(6)]

# Print generated random numbers in specific format
labels = ['A', 'B', 'C', 'D', 'E', 'R']
formatted_output = ', '.join([f"{label}: {num}" for label, num in zip(labels, random_numbers)])
print("Generated random numbers:", formatted_output)

# Count even and odd numbers
even_count = 0
odd_count = 0
for num in random_numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Number of even numbers:", even_count)
print("Number of odd numbers:", odd_count)
print()

print("Question no. 02") 
# write a program to make a list by taking 15 inputs fron the user and repat some inputs value as same and then delete all the repearted elemets of the list 
# Write a program to take 15 inputs from the user, allow duplicates, then remove repeated elements

# Initialize an empty list
user_input_list = []

# Take 15 inputs from the user
for i in range(15):
    user_input = int(input(f"Enter value {i + 1}: "))
    user_input_list.append(user_input)

# Remove duplicates by converting the list into a set, then back to a list
unique_list = list(set(user_input_list))

# Sort the list for better readability
unique_list.sort()

# Display the result
print("\nList with unique elements:")
print("INPUT :", user_input_list)
print("OUTPUT:", unique_list)
print()

print("Question no 3")
# write a proigram to create a dictonary called groceries with the valuse, items like "rice", "orange", "apple juice", like atleast 5 groceries item, performfollowing task:
# *Define a function called "calulated_bill" that takes one arguement food as input, in a funstion create avariabke tottal with an initial value of zero. for eaxch itme in the food list, add the price of the total_item,in the end return the total as input.
# *Make the following changes to your calculate_bill function:while loo[p through each item of food, only add the pice of the item of total   if the item's price is greater than 20. also add3 more itemsin your groceries item remove2 less priceitems in your previous groceries item. total the final output]

# Step 1: Create a dictionary called groceries with at least 5 items
groceries = {
    "rice": 25,
    "orange": 15,
    "apple juice": 30,
    "chicken": 55,
    "milk": 10,
    "bread": 35,
    "cheese": 40,
}

# Step 2: Define the calculate_bill function
def calculate_bill(food):
    total = 0
    for item in food:
        price = groceries.get(item, 0)
        if price > 20:
            total += price  # Add price to total
    return total  # Make sure return is outside the loop

# Step 3: Remove 2 low-price items
groceries.pop("orange", None)
groceries.pop("milk", None)

# Step 4: Add 3 new items
groceries["pasta"] = 22
groceries["steak"] = 60
groceries["vegetables"] = 18  # This won’t count in total (price ≤ 20)

# Step 5: Calculate final total bill
items_to_buy = ["rice", "apple juice", "chicken", "bread", "pasta", "steak", "vegetables"]
total_bill = calculate_bill(items_to_buy)

# Display output
print("The total bill for selected items is:", total_bill)

print("Question 04")
# write a programm to take username and password from the user and compare with store data , if the input matches the store datasbase and display the homepage with 
# multiple options othervise display invalid user, evet=yone shoul have two chnces to re enter the data , used decision and nested looping


# Stored username and password
stored_username = "user123"
stored_password = "pass123"

# Function to display the homepage
def display_home_page():
    print("\nWelcome to the home page!")
    print("Please select one of the following options:")
    print("1 - View Profile")
    print("2 - Settings")
    print("3 - Layout")

# Main program
def main():
    # Number of allowed attempts
    attempts = 2

    while attempts > 0:
        # Take username and password
        user_name = input("Enter username: ")
        password = input("Enter password: ")

        # Check credentials
        if user_name == stored_username and password == stored_password:
            display_home_page()
            break  # Exit loop once login is successful
        else:
            attempts -= 1
            print("Invalid username or password.")
            if attempts > 0:
                print(f"You have {attempts} attempt(s) left.\n")
            else:
                print("You have exhausted all login attempts.\n")

# Run the program
if __name__ == "__main__":
    main()
