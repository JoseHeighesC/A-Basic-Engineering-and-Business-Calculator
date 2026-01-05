#Name: Jose Augusto Heighes Claux 
#Main function for basic calculator operations. It handles the user input for operation type and two numbers, then does the calculation. It displays the available operations, gets numbers, and shows the result.
def basc_call():
    print("Basic calculations available:")
    options(basic_calc)
    bas_type = val_oper("basic calculation", basic_calc)
    first_num = num_basic("first number")
    second_num = num_basic("second number")
    result = per_basic(bas_type, first_num, second_num)
    print(f"The product from the {basic_calc[bas_type]} of the numbers {first_num:.2f} and {second_num:.2f} is {result:.2f}")
    return
#Handles the engineering calculations. It shows the available engineering equations, gets the user's choice, and calls the appropriate function based on the choice.
def eng_call():
    print("List of equations for engineering:")
    options(eng_equation)
    equ_type = val_oper("engineering operation", eng_equation)
    if equ_type == "2D":
        print("Shapes available:")
        options(shape_two_avai)
        sha_type = val_oper("shape", shape_two_avai)
        dim_two(sha_type)
    elif equ_type == "3D":
        print("Shapes available:")
        options(shape_three_avai)
        sha_type = val_oper("shape", shape_three_avai)
        dim_three(sha_type)
    elif equ_type == "CON":
        print("Conversions available:")
        options(conv_avai)
        type_con = val_oper("type of converstion", conv_avai)
        conve(type_con)
    return
#Handles the business calculations. It displays the available business equations, gets the user's choice, and calls the appropriate function based on the choice.
def bus_call():
    print("List of equations for Business:")
    options(bus_equation)
    equ_type = val_oper("Business operation", bus_equation)
    if equ_type == "INT":
        comp_inter()
    elif equ_type == "BRE":
        bre_point()
    return
#Prompts the user to enter a number and validates the input to ensure it is a valid float. It keeps prompting until a valid number is entered.
def num_basic(attempt):
    while True:
        try:
            num = float(input(f"Please enter the {attempt}: "))
            return num
        except ValueError:
            print("Please enter a number.")
            
#Prompts the user to enter a positive number with a specific label and unit. It validates the input to ensure it is a positive float, re-prompting as necessary.
def num_prompt(label, unit):
    while True:
        try:
            val = float(input(f"Please enter {label} {unit}: "))
            if val > 0:
                return val
            print(f"{label.capitalize()} must be positive.")
        except ValueError:
            print("Please enter a number.")
#Displays the available options from a given dictionary, printing each key-value pair in a formatted manner.
def options(op_avai):
    for key, value in op_avai.items():
        print(f"{key}: {value}")
    return
#Prompts the user to enter a value for a specific label and checks if it is in the provided list of desired types. It keeps prompting until a valid input is received.
def val_oper(label, des_type):
    while True:
        val = input(f"Please enter the desired {label}: ").upper()
        if val in des_type:
            return val
        print(f"{label.capitalize()} must match one of the options form the list")
#Performs basic arithmetic operations based on the provided symbol and two numbers. It handles addition, subtraction, multiplication, division, modulus, and exponentiation, including error handling for division and modulus by zero.
def per_basic(symbol, num1, num2):
    if symbol == "+":
        value = num1 + num2
    elif symbol == "-":
        value = num1 - num2
    elif symbol == "*":
        value = num1 * num2
    elif symbol == "/":
        if num2 == 0:
            sys.exit("Division by 0 is not available. Exiting program.")
        value = num1 / num2
    elif symbol == "MOD":
        value = num1 % num2
        if num2 == 0:
            sys.exit("Modulus by 0 is not available. Exiting program.")
    else:
        value = num1**num2
    return value
#Calculates the area and perimeter of 2D shapes (triangle, rectangle, circle) based on user input. It prompts for necessary dimensions, performs calculations, and displays the results.
def dim_two(shape):
    units = "in cm"
    if shape == "T":
        height = num_prompt("the height of the triangle", units)
        length = num_prompt("the length of the base of the triangle", units)
        side_lef = num_prompt("the length of the left side of the triangle", units)
        side_rig = num_prompt("the length of the right side of the triangle", units)
        area = (height * length) / 2
        perimeter = length + side_lef + side_rig
        print(f"Triangle: \nThe area is = {area:.2f} \nThe perimeter is = {perimeter:.2f}")
    elif shape == "R":
        width = num_prompt("the width of the rectangle", units)
        length = num_prompt("the length of the base of the rectangle", units)
        area = width * length
        perimeter = 2 * (width + length)
        print(f"Rectangle: \nThe area is = {area:.2f} \nThe perimeter is = {perimeter:.2f}")
    else:
        radius = num_prompt("the radius of the circle", units)
        area = math.pi * radius**2
        circumference  = 2 * math.pi * radius
        print(f"Circle: \nThe area is = {area:.2f} \nThe circumference is = {circumference:.2f}")
    return
    
#Calculates the volume and surface area of 3D shapes (cube, cylinder, cone) based on user input. It prompts for necessary dimensions, performs calculations, and displays the results.
def dim_three(ty_calc):
    units = "in cm"
    if ty_calc == "CUB":
        height = num_prompt("the height of the cube", units)
        sur_area = 6 * height**2
        volume = height**3
        print(f"Cube: \nThe volume is = {volume:.2f} \nThe surface area is = {sur_area:.2f}")
    elif ty_calc == "CYL":
        radius = num_prompt("the radius of the cylinder", units)
        height = num_prompt("the height of the cylinder", units)
        sur_area = 2 * math.pi * radius * height + 2 * math.pi * radius**2
        volume = math.pi * radius**2 * height
        print(f"Cylinder: \nThe volume is = {volume:.2f} \nThe surface area is = {sur_area:.2f}")
    else:
        radius = num_prompt("the radius of the cone", units)
        height = num_prompt("the height of the cone", units)
        sur_area = math.pi * radius * (radius + (height**2 + radius**2)**(1/2))
        volume = math.pi * radius**2 * (height / 3)
        print(f"Cone: \nThe volume is = {volume:.2f} \nThe surface area is = {sur_area:.2f}")
    return
#Converts between different units (meters to feet, feet to meters, kilograms to pounds, pounds to kilograms) based on user input. It prompts for the value to convert, performs the conversion, and displays the result.
def conve(conv_type):
    if conv_type == "M2F":
        units = "in m"
        meters = num_prompt("the distance", units)
        convers = meters * 3.28084
        print(f"{meters:.2f}{units} would be equal to {convers:.2f}ft")
    elif conv_type == "F2M":
        units = "in ft"
        feet = num_prompt("the distance", units)
        convers = feet / 3.28084
        print(f"{feet:.2f}{units} would be equal to {convers:.2f}m")
    elif conv_type == "K2P":
        units = "in kg"
        kilos = num_prompt("the weight", units)
        convers = kilos * 2.20462
        print(f"{kilos:.2f}{units} would be equal to {convers:.2f}lbs")
    else:
        units = "in lbs"
        pounds = num_prompt("the weight", units)
        convers = pounds / 2.20462
        print(f"{pounds:.2f}{units} would be equal to {convers:.2f}kg")
    return 
#Calculates the compound interest based on principal, annual interest rate, and time period. It prompts for necessary values, performs the calculation, and displays the result.
def comp_inter():
    principal = num_prompt("the principal", "amount")
    int_rate = num_prompt("the annuall interest rate", "enter as a decimal")
    time_period = num_prompt("the number of", "periods")
    #(P*(1+i)^n) - P
    comp_int = (principal * (1 + int_rate)**time_period) - principal
    int_rate = int_rate * 100
    print(f"The compound interest for a principal of {principal}, annual interest rate of {int_rate}%, and period of {time_period} would be {comp_int:.2f}")
    return
#Calculates the break-even point for a business based on fixed costs, variable costs per unit, and selling price per unit. It prompts for necessary values, performs the calculation, and displays the result.
def bre_point():
    fix_cost = num_prompt("the fixed", "cost")
    var_cost = num_prompt("the variable cost per", "unit")
    sell_price = num_prompt("the selling price per", "unit")
    #Break-Even point (units) = Fixed Costs ÷ (sales price per unit – variable costs per unit)
    if (sell_price - var_cost) <= 0:
        print("There is no break even point as the variable cost per unit is higher than or equal to the selling price per unit")
        return
    break_even = fix_cost / (sell_price - var_cost)
    print(f"The break even point for a busines with a fixed cost of {fix_cost}, variable cost of {var_cost} per unit, and selling price of {sell_price} per unit would be {break_even:.2f}")
    return

#Imports the modules needed.
import math
import sys

#Contains dictionaries that map user input options to their descriptions for different types of calculations and shapes.
eng_equation = {"2D": "Perimeter and Area of 2D Shapes", "3D": "Volume and Surface Area 3D Shapes", "CON": "Converstion"}
bus_equation = { "INT": "Compound Interest", "BRE": "Break-even Point"}
basic_calc = {"+": "Addition", "-": "Subtraction", "*": "Multiplication", "/": "Division", "MOD": "Modulus", "^": "Exponentiation"}
conv_avai = {"M2F": "Meters to Feet", "F2M": "Feet to Meters", "K2P": "Kilograms to Pounds",  "P2K": "Pounds to Kilograms"}
shape_two_avai = {"T": "Triangle", "R": "Rectangle", "C": "Circle"}
shape_three_avai = {"CUB": "Cube", "CYL": "Cylinder", "CON": "Cone"}
# Main code
print("This program is not case sensitive, lower case will work fine")
print("Do you want to perform a Basic(N), Engineering(E) or Business(B) calculation?")


#Prompts the user to choose the type of calculation they want to perform, Basic (N), Engineering (E), or Business (B). It makes sure that the input is valid by repeatedly asking until a correct option is given.
calc_type = input("Enter N, E or B: ").upper()
while calc_type != 'E' and calc_type != 'B' and calc_type != 'N':
    calc_type = input("Please enter either N for basic, E for engineering or B for business: ").upper()

#Handles the user input for operation type and two numbers, then does the calculation. It displays the available operations, gets numbers, and shows the result.
if calc_type == 'N':
    basc_call()

#Handles the engineering calculations. It displays the available engineering equations, gets the user's choice, and calls the appropriate function based on the choice.
elif calc_type == 'E':
    eng_call()

#Handles the business calculations. It displays the available business equations, gets the user's choice, and calls the appropriate function based on the choice.
elif calc_type == 'B':
    bus_call()
