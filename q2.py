#Check if a number is even or odd. 
def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"
number = 10
result = check_even_odd(number)
print(f"The number {number} is {result}.")
number = 15
result = check_even_odd(number)
print(f"The number {number} is {result}.")
