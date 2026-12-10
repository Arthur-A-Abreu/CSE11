import math

MAX_MONTHS = 600

def calculate_monthly_rate(annual_rate_percent):
    return annual_rate_percent / 100 / 12


def project_goal_months(principal, monthly_contribution, annual_rate_percent, target_amount):
    monthly_rate = calculate_monthly_rate(annual_rate_percent)
    months = 0
    current_amount = principal

    while current_amount < target_amount and months < MAX_MONTHS:
        current_amount += monthly_contribution
        current_amount *= (1 + monthly_rate)
        months += 1

    if months >= MAX_MONTHS:
        return None  # Target not reached within the maximum allowed months
    return months

def build_projection_schedule(principal, monthly_contribution, annual_rate_percent, months):
    monthly_rate = calculate_monthly_rate(annual_rate_percent)
    schedule = []

    current_amount = principal
    for month in range(1, months + 1):
        current_amount += monthly_contribution
        current_amount *= (1 + monthly_rate)
        schedule.append((month, current_amount))

    return schedule

def format_summary(target_amount, projected_months, final_balance):
    return f"Target Amount: ${target_amount:.2f}\nProjected Months: {projected_months}\nFinal Balance: ${final_balance:.2f}"

def get_float_input(prompt, min_value):
    while True:
        try:
            value = float(input(prompt))
            if min_value is not None and value < min_value:
                print(f"Please enter a value greater than or equal to {min_value}.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def main():
    print("Welcome to the Investment Projection Simulator!")

    principal = get_float_input("Enter the initial investment amount (principal): $", 0)
    monthly_contribution = get_float_input("Enter the monthly contribution amount: $", 0)
    annual_rate_percent = get_float_input("Enter the annual interest rate (in %): ", 0)
    target_amount = get_float_input("Enter the target amount you want to reach: $", 0)

    projected_months = project_goal_months(
        principal, monthly_contribution, annual_rate_percent, target_amount
    )

    if projected_months is None:
        print(f"Target amount of ${target_amount:.2f} cannot be reached within {MAX_MONTHS} months.")
        return

    schedule = build_projection_schedule(
        principal, monthly_contribution, annual_rate_percent, projected_months
    )
    final_balance = schedule[-1][1] if schedule else principal

    summary = format_summary(target_amount, projected_months, final_balance)
    print("\nProjection Summary:")
    print(summary)


if __name__ == "__main__":
    main()

