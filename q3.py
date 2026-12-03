
number = input("Enter a number:")
if number.isdigit():
    number = int(number)
    if number > 1 and number < 100:
        print("the number is between 1 and 100:")
    else:
        print("the number is not between 1 and 100:")