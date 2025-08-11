a = int(input("Enter a number: "))
b = int(input("Enter a number: "))

unit = input("Enter a unit(* or / or + or - or % or // : ")

if unit == "*":
    c = a * b
    print(f"Result is: {c}")
elif unit == "/":
    c = a / b
    print(f"Result is: {c}")
elif unit == "+":
    c = a + b
    print(f"Result is: {c}")
elif unit == "-":
    c = a- b
    print(f"Result is: {c}")
elif unit == "%":
    c = a % b
    print(f"Result is: {c}")
elif unit == "//":
    c = a // b
    print(f"Result is: {c}")
else:
    print("Invalid unit")