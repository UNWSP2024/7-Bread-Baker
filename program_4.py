# Name: Ariana Fafach
# Date: 3/6/2026
# Title: Program #4: Coordinates


# Program #4: Coordinates
# Write a distance function that will take two 3-dimensional coordinates (as input) 
# and will return (as output) the distance between those points in space.  
# The 3-dimensional coordinates must be stored as tuples.

# Now write a mainline that has the user enter the two tuples.  
# The mainline calls the distance function and stores the distance in a variable.  The mainline then displays the distance.  
# Also include exception handling to deal with faulty input.
# The distance between two points (x1,y1,z1) and (x2, y2, z2) is 
#    given by:   sqrt ((x2-x1)^2 + (y2 - y1)^2 + (z1 - z2)^2)

import math

try:

    # Distance function gets input from user, turns input into tuples storing the coordinates, then calculates and returnes the distance between the two points.
    def distance():
        
        # Get the first point from user:
        first_x_coordinate = float(input("Enter the x-value from the first coordinate:  "))
        first_y_coordinate = float(input("Enter the y-value from the first coordinate:  "))
        first_z_coordinate = float(input("Enter the z-value from the first coordinate:  "))

        # Get the second point from user:
        second_x_coordinate = float(input("Enter the x-value from the second coordinate:  "))
        second_y_coordinate = float(input("Enter the y-value from the second coordinate:  "))
        second_z_coordinate = float(input("Enter the z-value from the second coordinate:  "))
       
        # Convert first point from user into a tuple:
        first_coordinate = (first_x_coordinate, first_y_coordinate, first_z_coordinate)
        # Convert second point from user into a tuple:
        second_coordinate = (second_x_coordinate, second_y_coordinate, second_z_coordinate)

        # Calculate the distance between the two points:
        distance_between_points  = math.sqrt((second_coordinate[0] - first_coordinate[0])**2 + (second_coordinate[1] - first_coordinate[1])**2 + (first_coordinate[2] - second_coordinate[2])**2)

        return(distance_between_points)


    
    # Main function calls distance function and prints result:
    def main(distance_between_points):
        
        print(f"The distance between your two points is {distance_between_points:,.2f} units.")

    # Call main function and distance functon:
    main(distance())

# Exception tells the user that they can only input numbers:
except:
    
    print("Your input must be a number.")

