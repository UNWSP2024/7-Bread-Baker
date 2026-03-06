# Name: Ariana Fafach
# Date: 3/6/2006
# Title: Program #3: US_Population

def main():
    # Have the user input (using a loop) various information that contains three pieces of data: 
    # year, name of state, and population.  
    # Store all of this information in a list of lists.  For example it might be stored like this:
    
    # [[2010, "Maine", 1987435], [2010,"Minnesota",6873202], [2011, "Iowa", 3421988]]

    # Initialize loop of loops
    all_entered_values = []

    Quit = 'y'
    
    # While loop gets the data from the user and puts each data set into a list. It then puts each small list into the list of lists.
    while Quit == 'y':
       
       # Initialize the small loop:
       small_list = []

       # Get data from user:
       year = int(input("Enter the year:  "))
       name_of_state = input("Enter the name of the state:  ")
       population = int(input("Enter the population:  "))
       
       # Put the data into a small list:
       small_list.append(year)
       small_list.append(name_of_state)
       small_list.append(population)
        
       # Put the small list into the list of lists:
       all_entered_values.append(small_list)


       # Ask user if they want to enter another list of data:
       Quit = input("Would you like to enter another data set? Type 'y' for yes and anything else to quit:  ")
       
    print(all_entered_values)
    # The program will add the populations from all states in the list of list for that year only.
    # Pass the list and year to the sum_population_for_year

    return (all_entered_values)

def sum_population_for_year(all_entered_values):

    # Now have the user enter a year. 
    year_to_sum = int(input("Enter a year to calculate the total population of:  "))

    # Initialize total population variable:
    total_population = 0
    
    # Loop through and sum the populations for the appropriate year.
    for i in range (len(all_entered_values)):
        if all_entered_values[i][0] == year_to_sum:
            total_population += all_entered_values[i][2]

    # print the totalled population
    print(f"The total population in all states for {year_to_sum} is {total_population:,}.")

    return(total_population)


# Call the main function and the sum_population_for_year function:
if __name__ == '__main__':
    sum_population_for_year(main())