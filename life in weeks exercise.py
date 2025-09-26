age = input("What is your current age? ")

days_in_a_year = 365
weeks_in_a_year = 52
months_in_a_year = 12

age_as_int = int(age)
years_remaining = 90 - age_as_int
days_remaining = years_remaining * 365
weeks_remaining = years_remaining * 52
months_remaining = years_remaining * 12

message = (f"Your have {days_remaining} days, {weeks_remaining} weeks, {months_remaining} months")
print(message)