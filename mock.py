#number from the user
num = int(input("Enter a number: "))

#odd or even
if num % 2 == 0:
    print("The number is Even")
else:
    print("The number is Odd")

#Check if positive or negative
if num > 0:
    print("The number is Positive")
elif num < 0:
    print("The number is Negative")

#Find square
square = num ** 2
print("Square:", square)

#Find cube
cube = num ** 3
print("Cube:", cube)


