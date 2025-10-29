def valid_number(i):
    while True:
        try:
            return int(input(i))
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

def add_numbers(num1, num2): 
    return num1 + num2

def run_adder_program():
    print("Simple Adder Program")
    
    first_number = valid_number("Enter the first number: ")
    second_number = valid_number("Enter the second number: ")
    
    result = add_numbers(first_number, second_number)
    print(f"The sum of {first_number} and {second_number} is: {result}")

print(run_adder_program())