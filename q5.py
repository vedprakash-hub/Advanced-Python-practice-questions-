#  Find the sum of digits of a number. 
def sum_of_digits(n):
    sum = 0
    while n > 0:
        sum += n % 10
        n //= 10
    return sum
input_number = 12345
result = sum_of_digits(input_number)
print("Input number:", input_number)
print("Sum of digits:", result)
