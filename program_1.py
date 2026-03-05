# Name: Ariana Fafach
# Date: 3/5/2026   
# Title: Program #1: Rainfall


# Program #1: Rainfall
# Design a program that lets the user enter the total rainfall for each of 12 months into a list.
# The program should calculate and display the total rainfall for the year, 
# the average monthly rainfall, # and the months with the highest and lowest amounts.


# Define function to get the rainfall per month from user
def get_rainfall():

    # Start list of rainfall values
    rainfall_values = []

    # For loop asks the user for the rainfall for each month then puts each value into the rainfall_values list.
    for i in range(1, 13):
        rainfall = float(input(f"Enter the inches of rainfall for month {i}:  "))
        rainfall_values.append(rainfall)
    
    # Return the rainfall_values list   
    return rainfall_values

# Call get_rainfall function.
rainfall_values = get_rainfall()
        
# Define function to calculate and display the total rainfall, the average rainfall per month, and the highest and lowest amount of rainfall.
def calculate_values():

    # Calculate and display the total rainfall:
    total_rainfall = sum(rainfall_values)
    print(f"The total rainfall for the year is {total_rainfall:,} inches.")

    # Calculate and display the average rainfall:
    average_rainfall = total_rainfall/ 12
    print(f"The average rainfall per month is {average_rainfall:,.2f} inches.")

    # Find and display the higest amount of rainfall:
    highest_rainfall = max(rainfall_values)
    print(f"The highest amount of rainfall in a month was {highest_rainfall:,} inches.")

    # Find and display the lowest amount of rainfall:
    lowest_rainfall = min(rainfall_values)
    print(f"The lowest amount of rainfall in a month was {lowest_rainfall:,} inches.")

# Call function
calculate_values()

