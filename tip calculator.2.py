# two_digit_number = input("Type a two digit number")
# first_digit = two_digit_number [0]
# second_digit = two_digit_number [1]
# print(first_digit)
# print(second_digit)
# print(int(first_digit) + int(second_digit))



# height = input("enter your height in m: ")
# weight = input("enter your weight in kg: ")
# bmi = int(weight) / float(height) ** 2
# bmi_as_int = int(bmi)
# print(bmi_as_int)


# score = 0
# height = 1.8
# iswinning = True
# print(f"your score is {score}, your height is {height}")


# age = input("What is your current age?")
# age_as_int = int(age)
# years_remaining = 90 - age_as_int
# days_remaining = years_remaining * 365
# weeks_remaining = years_remaining * 52
# months_remaining = years_remaining * 12
#
# message = f"you have {days_remaining} days, {weeks_remaining} weeks, and {months_remaining} months left."
# print(message)

#
# print("Welcome to the tip calculator")
# total_bill = input("What was the total bill? $")
# percentage = input("What percentage tip would you like to give? ")
# people_to_split = input("How many people to split the bill? $")
#
# per_as_int = int(percentage) / 100
# tb_as_float  = float(total_bill) * float(per_as_int)
# result = float(total_bill) + float(tb_as_float)
# message = result / float(people_to_split)
# final_result = round(message)
# print(final_result)

print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give? 10, 12, or 15? "))
people = int(input("How many pwople to split the bill?"))
bill_with_tip = tip / 100 * bill + bill
print(bill_with_tip)