"""
Functions : 
    Functions are Re-Usable block of code that performs specific Task

Always give function name, the task it does
    
Syntax : 

def function_name(parameters  {optional} ):
    # Reusable code
    # return value (optional)

# Calling a function
function_name(parameters {optional})

"""

# def greetUser():
#     print("Hello User")

# greetUser()
# greetUser(),
# greetUser()



""" 
Parameters : Parameters are variable which a function can accept when it's called
Arguements : Arguements are data which we pass when we call a function
    There are 3 Types Arguements : 
        Positional Arguements
        Keyword Arguements
        Default Arguements
"""
# def greetUser(userName, age):
#     print(f"Hello {userName}")
#     print(f"You are {age} years old")

# greetUser(age = 18, userName = "ajay")
# greetUser("Vireshvar", 18)


# def addTwoNumber(a, b):
#     result = a + b 
#     print(result)

# Positional Arguement
# addTwoNumber(3, 5)
# addTwoNumber(9, 7)

# Keyword Arguements
# addTwoNumber(b = 7, a = 3)

""" 
Find Maximum of Three Numbers
- Function: findMaximum(a, b, c)
- Task: Accept three numbers and print the largest number.
"""

# def findMaximum(a, b, c):
#     if a > b and a > c:
#         print("A is greater", a)
#     elif b > c:
#         print("B is greater", b)
#     else:
#         print("C is greater", c)

# findMaximum(18,17,19)
# findMaximum(b = 20, c = 14, a = 15)


"""
2. Calculate Simple Interest
- Function: calculateSimpleInterest(principal, rate, time)
- Task: Calculate and print simple interest.
- Formula: (P × R × T) / 100
"""

# def calculateSimpleInterest(principal, rate, time):
#     simpleInterst = (principal * rate * time) / 100
#     print(simpleInterst)

# calculateSimpleInterest(50000, 7, 5)
# calculateSimpleInterest(10000, 5, 2)

"""
3. Temperature Converter
- Function: convertTemperature(celsius)
- Task: Convert Celsius into Fahrenheit and print the result.
- Formula: (C × 9/5) + 32
"""

# def convertTemperature(celcius):
#     farenheit = (celcius * 9/5) + 32
#     print(farenheit,"F")

# convertTemperature(-40)
# convertTemperature(32)

"""
Vowel Counter
- Create a function that accepts a string and returns the total number of vowels in it.
- Example: "Programming" → 3
"""
# def vowelCounter(string):
#     count = 0
#     for char in string.lower():
#         if char in "aeiou":
#             count += 1
#     return count

# print(vowelCounter("Hello World"))
# print(vowelCounter("India"))

"""
Reverse Word
- Create a function that accepts a word and returns its reverse.
- Example: "Python" → "nohtyP"
"""
# def reverse(str):
#     return str[::-1]

# print(reverse("Hello"))
"""
Prime Numbers Between Two Values
- Accept two numbers and return a list of all prime numbers between them.
- Example: 10, 30 → [11, 13, 17, 19, 23, 29]
"""

# def primeInRange(low, high):
#     primeList = []
#     for i in range(low, high + 1):
#         factor = 0
#         for j in range(1, i+1):
#             if i % j == 0:
#                 factor += 1

#         if factor == 2:
#             primeList.append(i)

#     return primeList

# print(primeInRange(10, 30))


""" 
Armstrong Number Checker
- Accept a number and check whether it is an Armstrong number.
- Example: 153 → True

Count of digits = 3

1^3 + 5^3 + 3^3
= 1 + 125 + 27 = 153
"""

# def armstrongCheck(number):
#     count = 0 
#     copy_n = number
#     while copy_n >= 1:
#         count += 1
#         copy_n //= 10

#     copy_n = number
#     sum = 0
#     while copy_n >= 1:
#         sum += (copy_n % 10) ** count
#         copy_n //= 10

#     return sum == number
# print(armstrongCheck(153))
# print(armstrongCheck(152))


""" 
Ticket Price Calculator
- Accept a person's age and return the ticket price.
- Below 5: Free
- 5 – 17: ₹100
- 18 – 59: ₹200
- 60 and above: ₹120
"""

# def ticketCalculator(age):
#     if age < 5:
#         return 0
#     elif age >= 5 and age <= 17:
#         return 100
#     elif age >= 18 and age <= 59:
#         return 200
#     else:
#         return 120

# print(ticketCalculator(3))
# print(ticketCalculator(13))
# print(ticketCalculator(30))
# print(ticketCalculator(80))
"""
Marks Above Average
- Accept a list of student marks.
- Calculate the average.
- Return all marks greater than the average.
"""

# def marksAboveAverage(marks):
#     avg = sum(marks) / len(marks)

#     aboveAverage = []

#     for i in marks:
#         if i > avg:
#             aboveAverage.append(i)

#     return aboveAverage

# print(marksAboveAverage([10, 20, 30, 40, 50]))


"""
Mobile Recharge Validator
- Accept recharge amount and return the corresponding plan category.
- Below ₹100: Basic
- ₹100–₹299: Standard
- ₹300–₹599: Premium
- ₹600 and above: Unlimited
"""

# def recharge(amount):
#     if amount < 100: 
#         return "Basic"
#     elif amount >= 100 and amount <= 299:
#         return "Standard"
#     elif amount >= 300 and amount <= 599:
#         return "Premium"
#     else:
#         return "Unlimited"

# print(recharge(59))
# print(recharge(159))
# print(recharge(359))
# print(recharge(959))

"""
Patient BMI Calculator
- Create a function calculate_bmi(weight, height).
- Accept patient weight in kilograms and height in metres.
- Calculate and return BMI.

BMI = WEIGHT / HEIGHT ^ 2

- Example: weight = 70, height = 1.75 → 22.86
"""

# def calculateBMI(weight, height):
#     return weight / height ** 2

# print(calculateBMI(97, 5.83))

""" 
• Underweight: Below 18.5 (higher risk of nutritional deficiency)
• Healthy / Normal Weight: 18.5 – 24.9
• Overweight: 25.0 – 29.9
• Obesity Class I: 30.0 – 34.9
• Obesity Class II: 35.0 – 39.9
• Obesity Class III (Severe): 40.0 or higher
"""

# def calculateBMI(weight, height):
#     bmi = weight / (height ** 2)

#     print("Your BMI Is : ", bmi)

#     if bmi < 18.5:
#         print("Underweight")
#     elif bmi >= 18.5 and bmi < 25:
#         print("Healthy/ Normal Weight")
#     elif bmi >= 25 and bmi < 30:
#         print("Overweight")
#     elif bmi >= 30 and bmi < 35:
#         print("Obesity Class I")
#     elif bmi >= 35 and bmi < 40:
#         print("Obesity Class II")
#     elif bmi >= 40:
#         print("Obesity Class III (SEVERE)")

# while True:
#     weight = float(input("Enter your weight in Kilograms : "))
#     height = float(input("Enter your Height in Meters : "))
#     calculateBMI(weight, height)



