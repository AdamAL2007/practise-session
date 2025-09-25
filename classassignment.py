#Adam Abu Laban 432002625


'''Hello miss Jeya'''


def triangle_type_checker(side_a, side_b, side_c):
    """
    type of triangle based on the lengths of its three sides.
    """
    #if all sides are equal
    if side_a == side_b == side_c:
        return "Equilateral"
    #if any two sides are equal
    elif side_a == side_b or side_a == side_c or side_b == side_c:
        return "Isosceles"
    #If no sides are equal
    else:
        return "Scalene"


#Get from the user
side_a = float(input("Enter side A: "))
side_b = float(input("Enter side B: "))
side_c = float(input("Enter side C: "))

# Call the function and print the result
triangle_type = triangle_type_checker(side_a, side_b, side_c)
print("The triangle is", triangle_type)
    


