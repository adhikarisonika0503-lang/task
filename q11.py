salary = float(input("Enter your salary: "))
year_of_service = int(input("Enter your years of service: "))
if year_of_service > 5:
    bonus = salary * 5 / 100
    print("Bonus amount:", bonus)
else:
    print("No bonus")