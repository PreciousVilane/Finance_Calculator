import math

''' Finance Calculator '''


print("\n===== Finance Calculator =====")
print("Choose one of the following options:")
print("1. Investment - Calculate investment growth")
print("2. Bond - Calculate home loan repayment")

# Get user choice
user_choice = input(
    "\nEnter either 'investment' or 'bond': "
).strip().lower()


# ******************* Investment Calculation *******************

if user_choice == "investment":

    print("\n--- Investment Calculator ---")

    # User inputs
    deposit = float(input("Enter deposit amount: R"))
    interest_rate = float(input("Enter annual interest rate (%): "))
    years = int(input("Enter number of years: "))

    interest_type = input(
        "Choose interest type ('simple' or 'compound'): "
    ).strip().lower()

    # Convert percentage to decimal
    rate = interest_rate / 100

    # Simple Interest Formula
    if interest_type == "simple":
        total_amount = deposit * (1 + rate * years)

        print("\n===== Result =====")
        print(f"Initial Deposit : R{deposit:.2f}")
        print(f"Interest Type   : Simple")
        print(f"Total Amount    : R{total_amount:.2f}")

    # Compound Interest Formula
    elif interest_type == "compound":
        total_amount = deposit * math.pow((1 + rate), years)

        print("\n===== Result =====")
        print(f"Initial Deposit : R{deposit:.2f}")
        print(f"Interest Type   : Compound")
        print(f"Total Amount    : R{total_amount:.2f}")

    else:
        print("\nError: Invalid interest type.")
        print("Please choose either 'simple' or 'compound'.")


# ******************* Bond Calculation *******************

elif user_choice == "bond":

    print("\n--- Bond Calculator ---")

    # User inputs
    house_value = float(input("Enter the house value: R"))
    interest_rate = float(input("Enter annual interest rate (%): "))
    months = int(input("Enter repayment period in months: "))

    # Convert annual interest rate to monthly decimal
    monthly_rate = (interest_rate / 100) / 12

    # Bond repayment formula
    repayment = (
        monthly_rate * house_value
    ) / (1 - (1 + monthly_rate) ** (-months))

    print("\n===== Result =====")
    print(f"Monthly Repayment : R{repayment:.2f}")


# ******************* Invalid Option *******************
else:
    print("\nError: Invalid selection.")
    print("Please enter either 'investment' or 'bond'.")