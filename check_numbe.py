def check_number(digit):
    if digit % 2 == 0:
        print("this is even")
    else:
        print("this is odd")
    return digit



digit = int(input("Enter a number:"))
result = check_number(digit)