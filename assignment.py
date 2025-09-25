AdamAbuLaban
432002625

'''Hello miss Jeya'''


def triangle_type_checker(side_a: float, side_b: float, side_c: float) -> str:
    """
    Type of triangle based on its three sides. The equilateral, isosceles and scalene
    """
#Equilateral → Sides A, B and C should are equal
    if side_a == side_b == side_c:
        return "Equilateral"
    #Isosceles → Only any two sides are equal
    elif side_a == side_b or side_b == side_c or side_a == side_c:
        return "Isosceles"
    #Scalene → All three sides are unequal
    else:
        return "Scalene"
    
    side_a = float(input("Enter side A: "))
    side_b = float(input("Enter side B: "))
    side_c = float(input("Enter side C: "))

    result = triangle_type_checker(side_a, side_b, side_c)
    print("The triangle is:", result)

