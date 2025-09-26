print("Welcome to Mc Donald's Bakeries")
print("Sign Up")
name = input("Full Name\n")
email = input("Email\n")
password = input("Password\n")
print("Login\n")
log_mail = input("Email\n")
log_pass = input("Password\n")
if log_mail != email:
    print("The email you provided is not register, please check the email and try again!")
elif log_pass != password:
    print("The password you provided is not correct, please check the password and try again!")
else:
    print("Welcome to the Home page! \n\nThis are the list of all the product available for order")

    items = ['Pizza', 'Hand bugger', 'Bread', 'Chin Chin', 'Peanut', 'Afang soup', 'Melon soup', 'Foo foo']
    print(items)
    order = input("\nWhat do you want to order today? Pizza, Hand bugger, Bread, Chin Chin, Peanut, Afang soup, Melon soup \n")

    if order == "Pizza":
        size = input("What size pizza do you want? S, M, or L ")
        add_pepperoni = input("Do you want pepperoni? Y or N ")
        extra_cheese = input("Do you want extra cheese? Y or N ")
        bill = 0
        if size == "S":
            bill += 15
        elif size == "M":
            bill += 20
        else:
            bill += 25

        if add_pepperoni == "Y":
            if size == "S":
                bill += 2
            else:
                bill += 3

        if extra_cheese == "Y":
            bill += 1

        print("\nInput the receiver details")
        input("First Name\n")
        input("Last Name\n")
        input("Email\n")
        print("Where will you like to receive you order?")
        input("State, town/city and street address\n")
        input("House number (optional)\n")
        input("Phone number\n")
        print("\nWhen will you like to receive your order?")
        date_time = input("Date and time\n")

        payment = input("\nHow will you like to pay? Pay on delivery or stripe ")
        if payment == "Pay on delivery":
            print(f"Your order will be available on {date_time}")
        elif payment == "stripe":
            p_methon = print("Which payment method do you want to use? Bank Transfer, Debit card")
            if p_methon == "Bank Transfer":
                print("Here is our account number \n8145815105 \nMoni points \nMc Donald's bakeries ")
            elif p_methon == "Debit card":
                input("input the 16 digit number at the back of your card\n")
                input("Input your four digit pin\n")
                input("your phone number\n")
                input("An OTP was send to you input the OTP here\n")
            else:
                print("Payment method invalid!")
        else:
            print("Payment method invalid!")
        print(f"Your final bill is ${bill}")

    elif order == "Hand bugger":
        size = input("What size Hand bugger do you want? S, M, or L ")
        add_pepperoni = input("Do you want pepperoni? Y or N ")
        extra_cheese = input("Do you want extra cheese? Y or N ")
        bill = 0
        if size == "S":
            bill += 10
        elif size == "M":
            bill += 15
        else:
            bill += 20

        if add_pepperoni == "Y":
            if size == "S":
                bill += 2
            else:
                bill += 3

        if extra_cheese == "Y":
            bill += 1
        print("Input the receiver details")
        input("First Name\n")
        input("Last Name\n")
        input("Email\n")
        print("Where will you like to receive your order?")
        input("State, town/city and street address\n")
        input("House number (optional)\n")
        input("Phone number\n")
        print("When will you like to receive your order?")
        date_time = input("Date and time\n")

        payment = input("How will you like to pay? Pay on delivery or stripe")
        if payment == "Pay on delivery":
            print(f"Your order will be available on {date_time}")
        elif payment == "stripe":
            p_methon = print("Which payment method do you want to use? Bank Transfer, Debit card")
            if p_methon == "Bank Transfer":
                print("Here is our account number \n8145815105 \nMoni points \nMc Donald's bakeries ")
            elif p_methon == "Debit card":
                input("input the 16 digit number at the back of your card\n")
                input("Input your four digit pin\n")
                input("your phone number\n")
                input("An OTP was send to you input the OTP here\n")
            else:
                print("Payment method invalid!")
        else:
            print("Payment method invalid!")
        print(f"Your final bill is ${bill}")

    elif order == "Bread":
        size = input("What size bread do you want? S, M, or L ")
        bill = 0
        if size == "S":
            bill += 3
        elif size == "M":
            bill += 5
        else:
            bill += 7
        print("Input the receiver details?")
        input("First Name\n")
        input("Last Name\n")
        input("Email\n")
        print("Where will you like to receive the order?")
        input("State, town/city and street address\n")
        input("House number (optional)\n")
        input("Phone number\n")
        print("When will you like to receive your order?")
        date_time = input("Date and time\n")

        payment = input("How will you like to pay? Pay on delivery or stripe")
        if payment == "Pay on delivery":
            print(f"Your order will be available on {date_time}")
        elif payment == "stripe":
            p_methon = print("Which payment method do you want to use? Bank Transfer, Debit card")
            if p_methon == "Bank Transfer":
                print("Here is our account number \n8145815105 \nMoni points \nMc Donald's bakeries ")
            elif p_methon == "Debit card":
                input("input the 16 digit number at the back of your card\n")
                input("Input your four digit pin\n")
                input("your phone number\n")
                input("An OTP was send to you input the OTP here\n")
            else:
                print("Payment method invalid!")
        else:
            print("Payment method invalid!")
        print(f"Your final bill is ${bill}")

    elif order == "Chin Chin":
        size = input("What size Chin chin do you want? S, M, or L ")
        bill = 0
        if size == "S":
            bill += 2
        elif size == "M":
            bill += 5
        else:
            bill += 7
        print("Input the receiver details")
        input("First Name\n")
        input("Last Name\n")
        input("Email\n")
        print("Where will you like to receive the order?")
        input("State, town/city and street address\n")
        input("House number (optional)\n")
        input("Phone number\n")
        print("When will you like to receive your order?")
        date_time = input("Date and time\n")

        payment = input("How will you like to pay? Pay on delivery or stripe")
        if payment == "Pay on delivery":
            print(f"Your order will be available on {date_time}")
        elif payment == "stripe":
            p_methon = print("Which payment method do you want to use? Bank Transfer, Debit card")
            if p_methon == "Bank Transfer":
                print("Here is our account number \n8145815105 \nMoni points \nMc Donald's bakeries ")
            elif p_methon == "Debit card":
                input("input the 16 digit number at the back of your card\n")
                input("Input your four digit pin\n")
                input("your phone number\n")
                input("An OTP was send to you input the OTP here\n")
            else:
                print("Payment method invalid!")
        else:
            print("Payment method invalid!")
        print(f"Your final bill is ${bill}")

    elif order == "Peanut":
        size = input("What size Peanut do you want? S, M, or L ")
        bill = 0
        if size == "S":
            bill += 2
        elif size == "M":
            bill += 5
        else:
            bill += 7
        print("Input the receiver details")
        input("First Name\n")
        input("Last Name\n")
        input("Email\n")
        print("Where will you like to receive your order?")
        input("State, town/city and street address\n")
        input("House number (optional)\n")
        input("Phone number\n")
        print("When will you like to receive your order?")
        date_time = input("Date and time\n")

        payment = input("How will you like to pay? Pay on delivery or stripe")
        if payment == "Pay on delivery":
            print(f"Your order will be available on {date_time}")
        elif payment == "stripe":
            p_methon = print("Which payment method do you want to use? Bank Transfer, Debit card")
            if p_methon == "Bank Transfer":
                print("Here is our account number \n8145815105 \nMoni points \nMc Donald's bakeries ")
            elif p_methon == "Debit card":
                input("input the 16 digit number at the back of your card\n")
                input("Input your four digit pin\n")
                input("your phone number\n")
                input("An OTP was send to you input the OTP here\n")
            else:
                print("Payment method invalid!")
        else:
            print("Payment method invalid!")
        print(f"Your final bill is ${bill}")

    elif order == "Afang soup":
        amount = input("What amount of soup do you want? 1ltr, 2ltr, or 5ltr ")
        meat = input("What meat do you want? Turkie, Chicken, Goat or Cow ")
        fish = input("What fish do you want? Cat fish, Ice fish")
        gar_foo = input("want will you like? Garri or Foo foo")
        bill = 0
        if amount == "1ltr":
            bill += 15
        elif amount == "2ltr":
            bill += 20
        else:
            bill += 25

        if meat == "Turkie":
            bill += 6
        elif meat == "Chicken":
            bill += 3
        elif meat == "Goat":
            bill += 3
        else:
            bill += 5
        if gar_foo == "Garri":
            bill += 1
        elif gar_foo == "Foo foo":
            bill += 1
        else:
            print(f"Your final bill is ${bill}")
        print("Input the receiver details")
        input("First Name\n")
        input("Last Name\n")
        input("Email\n")
        print("Where will you like to receive your order?")
        input("State, town/city and street address\n")
        input("House number (optional)\n")
        input("Phone number\n")
        print("When will you like to receive your order?")
        date_time = input("Date and time\n")

        payment = input("How will you like to pay? Pay on delivery or stripe")
        if payment == "Pay on delivery":
            print(f"Your order will be available on {date_time}")
        elif payment == "stripe":
            p_methon = print("Which payment method do you want to use? Bank Transfer, Debit card")
            if p_methon == "Bank Transfer":
                print("Here is our account number \n8145815105 \nMoni points \nMc Donald's bakeries ")
            elif p_methon == "Debit card":
                input("input the 16 digit number at the back of your card\n")
                input("Input your four digit pin\n")
                input("your phone number\n")
                input("An OTP was send to you input the OTP here\n")
            else:
                print("Payment method invalid!")
        else:
            print("Payment method invalid!")
        print(f"Your final bill is ${bill}")

        # additional_order = input("Would you like to place another order? Y, N ")
        # if additional_order == "Y":
        #     print("What do you want to order? Pizza, Hand bugger, Bread, Chin Chin, peanut, Afang soup, Melonsoup or Foo foo")
        # print(f"Your final bill is ${bill}")

    elif order == "Melon soup":
        amount = input("What amount of soup do you want? 1ltr, 2ltr, or 5ltr ")
        meat = input("What meat do you want? Turkie, Chicken, Goat or Cow ")
        fish = input("What fish do you want? Cat fish, Ice fish")
        gar_foo = input("want will you like? Garri or Foo foo")
        bill = 0
        if amount == "1ltr":
            bill += 15
        elif amount == "2ltr":
            bill += 20
        else:
            bill += 25

        if meat == "Turkie":
            bill += 6
        elif meat == "Chicken":
            bill += 3
        elif meat == "Goat":
            bill += 3
        else:
            bill += 5
        if gar_foo == "Garri":
            bill += 1
        elif gar_foo == "Foo foo":
            bill += 1
        else:
            print(f"Your final bill is ${bill}")
        print("Input the receiver details")
        input("First Name\n")
        input("Last Name\n")
        input("Email\n")
        print("Where will you like to receiver your order?")
        input("State, town/city and street address\n")
        input("House number (optional)\n")
        input("Phone number\n")
        print("When will you like to receive your order?")
        date_time = input("Date and time\n")

        payment = input("How will you like to pay? Pay on delivery or stripe")
        if payment == "Pay on delivery": 
            print(f"Your order will be available on {date_time}")
        elif payment == "stripe":
            p_methon = print("Which payment method do you want to use? Bank Transfer, Debit card")
            if p_methon == "Bank Transfer":
                print("Here is our account number \n8145815105 \nMoni points \nMc Donald's bakeries ")
            elif p_methon == "Debit card":
                input("input the 16 digit number at the back of your card\n")
                input("Input your four digit pin\n")
                input("your phone number\n")
                input("An OTP was send to you input the OTP here\n")
            else:
                print("Payment method invalid!")
        else:
            print("Payment method invalid!")
        print(f"Your final bill is ${bill}")

    # additional_order = input("Would you like to place another order? Y, N ")
    # if additional_order == "Y":
    #     print(
    #         "What do you want to order? Pizza, Hand bugger, Bread, Chin Chin, peanut, Afang soup, Melonsoup or Foo foo")
    # print(f"Your final bill is ${bill}")


# input("name")
# input("description")
# input("size")

