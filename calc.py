import math, cmath, textwrap, warnings, random, time
import sympy as sp
from spellchecker import SpellChecker

spell = SpellChecker()

a = sp.symbols('a')
x = sp.symbols('x')
b = sp.symbols('b')
c = sp.symbols('c')
m = sp.symbols('m')

expr = a * x ** 2 + b * x + c
y = m * x + b

warnings.filterwarnings("ignore")
errors = (ValueError, TypeError, NameError, SyntaxError, ZeroDivisionError, IndexError)

loop_counter = 0

def Errors():
    print("Undefined")
def base(length, errors):
    width = input("Enter the width: ")
    hieght = input("Enter the hieght: ")
    
    try:
        base = float(width) * float(hieght) * float(length)
        print(base)
    except (errors):
        print('Undefined')
def Hexagon(x, length, errors):
    try:
        math_stuff = 3 * math.sqrt(3) / 2
        area_2 = math_stuff * float(x) ** 2 * float(length)
        print(area_2)
    except (errors):
        print('Undefined')
def cube_surface(errors):
    width = input("Enter the width: ")
    hieght = input("Enter the hieght: ")
            
    try:
        area = float(width) * float(hieght)
        surface_area = area * 6
        print(surface_area)
    except (errors):
        print('Undefined')
def letter_logic(text):
    for c in text:
        print(c, end='', flush=1);time.sleep(0.10)

class area_logic:
    area_text = 'area_shit'
    def __init__(self, shape, area, unit):
        self.shape = shape
        self.area = area
        self.unit = unit
    def __str__(self):
        return f"The {shape} has a area of {area}{unit}!"
 
option_text = "Enter an operation or if you don't know what one is type help for a list of all operations in this program: "
list_text = "calc, pow, sqrt, distance, pythagorean theorem, area, temp converter, weight on earth, quadratic formula, slope-intercept, percentage, spellcheck and spelling corrections/word counter, volume, surface area, random number generator, simp algebra, mass converter"
List_of_3D_shapes = "Cube, Rectangel, Sphere, Cylinder, Cone, Triangular prism, Octagonal prism, Trapezoidal prism"
list_of_shapes = "Circle, Rectangle, Triangle, Trapezoid, Ellipse, Regular Hexagon, Kite, Equilateral Triangle, Annulus, Circular Sector"
area_text = "Enter a shape if you dont know the name of one then type (list of shapes) for a list of shapes after this you will be sent back to choose a operator: "
circular_sector = "How many digrees of the sector are there?: "

while True:
    print()
    operation = input(textwrap.fill(option_text, width=34))
    print()

    if operation.capitalize() == "Calc":
        loop_counter += 1
        
        while loop_counter >= -1:
            try:
                print(eval(input('>>>>')))
            except (errors):
                Errors()
                
            loop_counter -= 1
            if loop_counter == 0:
                stay = input("Enter stay if you would like to stay or the number of times that you woulf like to stay in this mode. Or enter anything else to leave: ")
                if stay.capitalize() == 'Stay':
                    loop_counter += 1
                elif stay.isdigit():
                    try:
                        loop_counter += int(stay)
                    except(errors):
                        Errors()
                else:
                    break

    elif operation.capitalize() == "Pow":
        text = 'Enter a number: ';letter_logic(text)
        num1 = input('')
        text = 'Enter another number: ';letter_logic(text)
        num2 = input('')
        
        try:
            result = pow(float(num1), float(num2))
            print(result)
        except (errors):
            Errors()
            
    elif operation.capitalize() == "Sqrt":
        text = 'Enter a number: ';letter_logic(text)
        num1 = input('')
        
        try:
            result = cmath.sqrt(float(num1))
            print(result)
        except (errors):
            Errors()
            
    elif operation.capitalize() == "Distance":
        text = 'Enter the first X value: ';letter_logic(text)
        first_x_value = input('')
        text = 'Enter the second X value: ';letter_logic(text)
        second_x_value = input('')
        
        try:
            result_one = float(first_x_value) - float(second_x_value)
            result_one_two = result_one ** 2
        except (errors):
            Errors()
        
        text = 'Enter the first Y value: ';letter_logic(text)
        first_y_value = input('')
        text = 'Enter the second Y value: ';letter_logic(text)
        second_y_value = input('')
        
        try:
            result_two = float(first_y_value) - float(second_y_value)
            result_two_two = result_two ** 2
            
            result = result_one_two + result_two_two
            print(math.sqrt(result))
        except(errors):
            Errors()
            
    elif operation.capitalize() == "Pythagorean theorem":
        text = 'Enter side a: ';letter_logic(text)
        a = input('')
        text = 'Enter side b: ';letter_logic(text)
        b = input('')
        
        try:
            c_squared = float(a) ** 2 + float(b) ** 2
            c = math.sqrt(c_squared)
            print(c)
        except (errors):
            Errors()
            
    elif operation.capitalize() == "Area":
            shape = input(textwrap.fill(area_text, width=37))
            print()
            
            if shape.capitalize() == "Circle":
                shape = 'circle'
                
                print()
                text = 'Enter the radius: ';letter_logic(text)
                radius = input('')
                
                try:
                    area = float(radius) ** 2 * math.pi
                    unit = 'km'
                    sp = area_logic(shape, area, unit)
                    print(sp)
                except (errors):
                    Errors()
                    
            elif shape.capitalize() == "Rectangle":
                print()
                length = 1
                
                base(length, errors)
                    
            elif shape.capitalize() == "Triangle":
                shape = 'triangle'
                print()
                text = 'Enter the base: ';letter_logic(text)
                base = input('')
                text = 'Enter the hieght: ';letter_logic(text)
                hieght = input('')
                
                try:
                    num1 = float(base) * float(hieght)
                    area = num1 / 2
                    unit = 'km'
                    sp = area_logic(shape, area, unit)
                    print(sp)
                except (errors):
                    Errors()
                    
            elif shape.capitalize() == "Trapezoid":
                print()
                shape = 'trapezoid'
                text = 'Enter the length of the top line: ';letter_logic(text)
                length1 = input('')
                text = 'Enter the length of the bottom line: ';letter_logic(text)
                length2 = input('')
                    
                try:
                    length = float(length1) + float(length2)
                    num1 = length / 2
                except(errors):
                    Errors()
                    
                text = 'Enter the hieght: ';letter_logic(text)
                height = input('')
                    
                try:
                    area = num1 * float(height)
                    unit = 'km'
                    sp = area_logic(shape, area, unit)
                    print(sp)
                except (errors):
                    Errors()
                        
            elif shape.capitalize() == "Ellipse":
                print()
                text = 'Enter the min radius: ';letter_logic(text)
                min_radius = input('')
                text = 'Enter the max radius: ';lettet_logic(text)
                max_radius = input('')
                    
                try:
                    num = float(min_radius) * float(max_radius)
                    area = num * math.pi
                        
                    print(area)
                except (errors):
                    Errors()
                    
            elif shape.capitalize() == "Kite":
                print()
                text = 'Enter the length: ';letter_logic(text)
                length = input('')
                text = 'Enter the width: ';letter_logic(text)
                width = input('')
                
                try:
                    area = float(length) * float(width) / 2
                    
                    print(area)
                except (errors):
                    Errors()
                    
            elif shape.capitalize() == "Annulus":
                print()
                text = 'Enter the outer radius: ';letter_logic(text)
                a = input('')
                b = input("Enter the inner radius: ")
                
                try:
                    num = math.pi * float(a) ** 2
                    area = num - math.pi * float(b) ** 2
                    print(area)
                except (errors):
                    Errors()
                    
            elif shape.capitalize() == "Regular hexagon":
                print()
                text = 'Enter one side length: ';letter_logic(text)
                x = input('')
                length = 1
                
                Hexagon(x, length)
                    
            elif shape.capitalize() == "Equilateral triangle":
                print()
                text = 'Enter the length of one of the sides: ';letter_logic(text)
                side = input('')
                
                try:
                    num = math.sqrt(3)
                    num2 = num / 4
                    area = float(side) ** 2 * num2
                    
                    print(area)
                except (errors):
                    Errors()
                    
            elif shape.capitalize() == "Circular sector":
                print()
                degrees = input(textwrap.fill(circular_sector, width=37))
                text = 'What is the side length?: ';letter_logic(text)
                side_length = input('')
                
                try:
                    part1 = float(side_length) ** 2 * math.pi
                    part2 = float(degrees) / 360
                    area = part1 * part2
                    
                    print(area)
                except (errors):
                    Errors()
                    
            elif shape.capitalize() == "List of shapes":
                print(textwrap.fill(list_of_shapes, width=38))
                    
            else:
                Errors()
                
    elif operation.capitalize() == "Temp converter":
        text = 'What would you like to convert? (fahrenheit, celsius, kelvin): ';letter_logic()
        temp = input('')
        
        if temp.capitalize() == "Fahrenheit to celsius":
            print()
            text = 'Enter the temp in fahrenheit: ';letter_logic(text)
            fahrenheit = input('')
            
            try:
                num = int(fahrenheit) - 32
                celsius_temp = num * 5 / 9
                print(f"{celsius_temp} C")
            except (errors):
                Errors()
                
        elif temp.capitalize() == "Celsius to fahrenheit":
            print()
            text = 'Enter the temp in fahrenheit: ';letter_logic(text)
            celcius = input('')
            
            try:
                temp = 9 / 5 * int(celcius) + 32
                print(f"{temp} C")
            except (errors):
                Errors()
                
        elif temp.capitalize() == "Celsius to kelvin":
            print()
            text = 'Enter the temp in celsius: ';letter_logic(text)
            celsius = input('')
            
            try:
                temp = int(celsius) + 273.15
                print(f"{temp} K")
            except (errors):
                Errors()
                
        elif temp.capitalize() == "Fahrenheit to kelvin":
            print()
            text = 'Enter the temp in fahrenheit: ';letter_logic(text)
            fahrenheit = input('')
            
            try:
                celsius = int(fahrenheit) - 32
                celsius_temp = celsius * 5 / 9
                kelvin_temp = celsius_temp + 273.15
                print(f"{round(kelvin_temp,2)} K")
            except (errors):
                Errors()
                
        elif temp.capitalize() == "Kelvin to celsius":
            print()
            text = 'Enter the temp in Kelvin: ';letter_logic()
            kelvin_temp = input('')
            
            try:
                celcius_temp = float(kelvin_temp) - 273.15
                print(f"{round(celsius_temp)} C")
            except (errors):
                Errors()
                
        elif temp.capitalize() == "Kelvin to fahrenheit":
            print()
            text = 'Enter the temp in Kelvin: ';letter_logic(text)
            kelvin_temp = input('')
            
            try:
                celcius_temp = float(kelvin_temp) - 273.15
                fahrenheit_temp = 9 / 5 * int(celsius_temp) + 32
                print(f"{farenheit_temp} F")
            except (errors):
                Errors()
                
    elif operation.capitalize() == "Weight on earth":
        text = 'Enter the mass: ';letter_logic(text)
        mass = input('')
        
        try:
            IDK_what_to_put_here = "".join(char for char in mass if not char.isalpha())
            result = float(IDK_what_to_put_here) * 9.8 / 1000
            print(f"{result}N")
        except (errors):
            Errors()
            
    elif operation.capitalize() == "Quadratic formula":
        while operation.capitalize() == "Quadratic formula":
            text = 'Enter a substitute for a, if you dont have one enter a: ';letter_logic(text)
            a_sub = input('')
            text = 'Enter a substitute for x, if you dont have one enter x: ';letter_logic(text)
            x_sub = input('')
            text = 'Enter a substitute for b, if you dont have one enter b: ';letter_logic(text)
            b_sub = input('')
            text = 'Enter a substitute for c, if you dont have one enter c: ';letter_logic(text)
            c_sub = input('')
            
            try:
                print()
                sp.pprint(sp.solve(expr.subs({a:a_sub, x:x_sub, b:b_sub, c:c_sub}), dict=True))
            except (errors):
                Errors()
                
            text = 'Would you like to stay in this mode?: ';letter_logic(text)
            stay = input('')
            if stay.capitalize() == 'Yes':
                print()
            else:
                break
                
    elif operation.capitalize() == "Slope-interrcept":
        while operation.capitalize() == "Slope-interrcept":
            text = 'Enter a substitute for m, if you dont have one enter m: ';letter_logic(text)
            m_sub = input('')
            text = 'Enter a substitute for x, ig you dont have one enter x: ';letter_logic(text)
            x_sub = input('')
            text = 'Enter a substitute for b, if you dont have one enter b: ';letter_logic(text)
            b_sub = input('')
            
            try:
                print()
                sp.pprint(sp.solve(y.subs({m:m_sub, x:x_sub, b:b_sub}), dict=True))
            except (errors):
                Errors()
                 
            text = 'Would you like to stay in this mode?: ';letter_logic(text)
            stay = input('')
            if stay.capitalize() == 'Yes':
                print()
            else:
                 break
            
    elif operation.capitalize() == "Percentage":
        while operation.capitalize() == "Percentage":
            text = 'Enter percent of_: ';letter_logic(text)
            Is = input('')
            text = 'Is _: ';letter_logic(text)
            of = input('')
            
            try:
                percentage = (float(Is) / float(of)) * 100
                print(f"{round(percentage)}%")
            except (errors):
                Errors()
                    
            text = 'Would you like to stay in this mode?: ';letter_logic(text)
            stay = input('')
            if stay.capitalize() == 'Yes':
                print()
            else:
                break
            
    elif operation.capitalize() == "Spellcheck and spelling corrections":
        while operation.capitalize() == "Spellcheck and spelling corrections":
            text = 'Enter a word or sentence to check the spelling: ';letter_logic(text)
            user_text = input('')
            
            word = user_text.split()
            words = len(word)
            misspelled_words = spell.unknown(word)
            
            if not misspelled_words:
                text = 'Everything is spelt correctly!';letter_logic(text)
                print(f"And there are {words} words")
            else:
                for word in misspelled_words:
                    print(f"{word} ---> {spell.correction(word)}")
                    
            text = 'Would you like to stay in this mode?: ';letter_logic()
            stay = input('')
            if stay.capitalize() == 'Yes':
                print()
            else:
                break
                
    elif operation.capitalize() == "Volume":
        text = 'Here is a list of what shapes this operation can calculate the volume of';letter_logic(text)
        print()
        print(textwrap.fill(List_of_3D_shapes, width=41))
        print()
        text = 'Enter a shape from the list: ';letter_logic(text)
        shape = input('')
        
        if shape.capitalize() == "Cube":
            print()
            text = 'Enter the length: ';letter_logic(text)
            length = input('')
            
            base(length, errors)
            
        elif shape.capitalize() == "Rectangel":
            print()
            text = 'Enter the length: ';letter_logic(text)
            length = input('')
            
            base(length, errors)
                
        elif shape.capitalize() == "Sphere":
            print()
            text = 'Enter the radius: ';letter_logic(text)
            radius = input('')
            
            try:
                volume = 4 / 3 * math.pi * float(radius) ** 3
                print(volume)
            except (errors):
                Errors()
        
        elif shape.capitalize() == "Cylinder":
            print()
            text = 'Enter the radius: ';letter_logic(text)
            radius = input('')
            text = 'Enter the hieght: ';letter_logic(text)
            hieght = input('')
            
            try:
                area = math.pi * float(radius) ** 2
                volume = area * float(hieght)
                print(volume)
            except (errors):
                Errors()
                
        elif shape.capitalize() == "Pyramid":
            print()
            text = 'Enter the width: ';letter_logic(text)
            width = input('')
            text = 'Enter the length: ';letter_logic(text)
            length = input('')
            text = 'Enter the hieght: ';letter_logic(text)
            hieght = input('')
            
            base(width, hieght, length)
            
        elif shape.capitalize() == "Cone":
            print()
            text = 'Enter the radius: ';letter_logic(text)
            radius = input('')
            text = 'Enter the hieght: ';letter_logic(text)
            hieght = input('')
            
            try:
                volume = 1 / 3 * math.pi * float(radius) ** 2 * float(hieght)
                print(volume)
            except (errors):
                Errors()
                
        elif shape.capitalize() == "Triangular prism":
            print()
            text = 'Enter the width: ';letter_logic(text)
            width = input('')
            text = 'Enter the hieght: ';letter_logic(text)
            hieght = input('')
            length = input("Enter the length: ")
            
            try:
                base = float(width) * float(hieght) / 2
                volume = base * float(length)
                
                print(volume)
            except (errors):
                Errors()
            
        elif shape.capitalize() == "Octagonal prism":
            print()
            x = input("Enter a side length: ")
            length = input("Enter the length of it: ")
            
            Hexagon(x, length)
            
        elif shape.capitalize() == "Trapezoidal prism":
            print()
            side_a = input("Enter the length of side a: ")
            side_b = input("Enter the length of side b: ")
            distance = input("Enter the disance betwen them: ")
            length = input("Enter the length: ")
            
            try:
                area = float(side_a) + float(side_b)
                area_2 = area / 2
                volume = area_2 * float(distance) * float(length)
                
                print(volume)
            except (errors):
                Errors()
            
        else:
            Errors()
            
    elif operation.capitalize() == "Surface area":
        while operation.capitalize() == "Surface area":
            print("This part of the program can only solve for:")
            print()
            print("Cube, Sphere, Cylinder")
            shape = input("Enter a shape: ")
            
            if shape.capitalize() == "Cube":
                print()
                cube_surface(errors)
                
            elif shape.capitalize() == "Sphere":
                print()
                radiuse = input("Enter the radiuse: ")
                
                try:
                    surface_area = 4 * math.pi * float(radiuse) ** 2
                    print(surface_area)
                except (errors):
                    Errors()
            elif shape.capitalize() == "Cylinder":
                print()
                radius = input("Enter the radius of a side: ")
                hieght = input("Enter the hieght: ")
                
                try:
                    part_1 = 2 * math.pi * float(radius) ** 2
                    part_2 = 2 * math.pi * float(radius) * float(hieght)
                    surface_area = part_1 + part_2
                    
                    print(surface_area)
                except (errors):
                    Errors()
                    
            stay = input("Would you like to stay in this mode?: ")
            if stay.capitalize() =='Yes':
                print()
            else:
                break
        
    elif operation.capitalize() == "Random number generator":
        while operation.capitalize() == "Random number generator":
            print()
            num_of_nums = input("Enter the number of random numbers you would like: ")
            min_num = input("Enter a min number: ")
            max_num = input("Enter a max number: ")
            
            try:
                for i in range(num_of_nums):
                    print(random.randint(int(min_num), int(max_num)), end=' ')
                    print()
            except (errors):
                Errors()
                
            stay = input("Would you like to stay in this mode?: ")
            if stay.capitalize() == 'Yes':
                print()
            else:
                break
                
    elif operation.capitalize() == 'Mass convertor':
        pr1 = input("Enter what you would like to convert: ")
        
        letters = []
        
        try:
            remover = pr1.replace('-', '')
            
            spliter1 = remover.split('>')
            
            for char in spliter1[0]:
                if char.isalpha():
                    letters.append(char)
                    
            spliter1_str = str(spliter1[0])
            spliter2 = spliter1_str.split(letters[0])
            mass_spliter = spliter1_str.split(spliter1_str[-3])
            
            if mass_spliter[-1].lower() == 'kg':
                answer = float(spliter2[0]) * 1000
                
                str_answer = str(answer)
                answer_spliter = str_answer.split('.')
                
                if answer_spliter[-1] == '0':
                    print(f"{spliter2[0]}kg={round(answer)}g")
                else:
                    print(f"{spliter2[0]}kg={answer}g")
                
            else:
                answer = float(spliter2) / 1000
                
                str_answer = str(answer)
                answer_spliter = str_answer.split('.')
                
                if answer_spliter[-1] == '0':
                    print(f"{spliter2[0]}g={round(answer)}kg")
                else:
                    print(f"{spliter2[0]}g={answer}kg")
        except(errors):
            Errors()
            
    elif operation.capitalize() == "Simp algebra":
        while operation.capitalize() == "Simp algebra":
            print("This part of the program is not finished yet!")
            print("This part of the program can only solve eqations like:")
            print()
            print("1-89=x, 56+21=t and 97*31=v")
            text = input("Enter a algebraic eqation: ")

            counter = 0
            letter = []
            answer = []
            numbers = []
            symbols = -1
            known_numbers = []

            try:
                if text[-1].isalpha():
                    step1 = letter.append(text[-1])
                    step2 = text.replace(text[-1], '').replace('=', '')
                    step3 = eval(step2)
                    
                    print(f"{letter[0]} = {step3}")
                    
                else:
                    for char in text:
                        if char.isalpha():
                            break
                        else:
                            counter += 1
                    letter.append(text[counter]);removal = text.replace(text[counter], '')
                    
                    spliter1 = removal.split('=')
                    
                    if spliter1[-1].isdigit():
                        answer.append(spliter1[-1])
                        
                        spliter2 = spliter1[0].split('+')
                        for digit in spliter2:
                            if digit == '-':
                                symbols += 1
                            else:
                                try:
                                    real_number = float(digit)
                                    numbers.append(real_number)
                                except (ValueError):
                                    pass
                                
                        for number in numbers:
                            ac_num = number * -1
                            known_numbers.append(ac_num)
                            solver1 = sum(known_numbers) + float(answer[0])
                        
                        if symbols >= 0:
                            solved = solver1 * -1
                        else:
                            solved = solver1
                            
                        solved_str = str(solved)
                        
                        if solved_str[-1] == '0':
                            print(f"{letter[0]}={int(solved)}")
                        else:
                            print(f"{letter[0]}={solved}")

            except(errors):
                Errors()
                
    elif operation.capitalize() == "Help":
        print(textwrap.fill(list_text, width=37))
            
    else:
        print(f"{operation} is invalid please try again")
        