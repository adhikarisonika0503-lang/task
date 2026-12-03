age = int(input("Enter your age: "))
monthly_income = float(input("Enter your monthly income: "))
credit_score = int(input("Enter your credit score: "))
if age >= 21 and age <= 60 and monthly_income >= 30000 and credit_score >= 700:
    print("Loan Approved")
else:
    print("Loan Rejected")