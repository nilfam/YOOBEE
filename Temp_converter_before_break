def convert_temperature(text):
    unit = text[:1]
    number = text[1:]

    # Remove a sign and one decimal point for the digit check.
    digits = number
    if digits[:1] == "-" or digits[:1] == "+":
        digits = digits[1:]

    if not digits.replace(".", "", 1).isdecimal():
        print("Invalid input. Please enter the temperature with the correct 'C' or 'F' prefix.")
    elif unit == "F":
        celsius = (float(number) - 32) * 5 / 9
        print(f"{text} degrees Fahrenheit is converted to {celsius:.2f} degrees Celsius")
    elif unit == "C":
        fahrenheit = float(number) * 9 / 5 + 32
        print(f"{text} degrees Celsius is converted to {fahrenheit:.2f} degrees Fahrenheit")
    else:
        print("Invalid input. Please enter the temperature with the correct 'C' or 'F' prefix.")


temperature = input("Enter a temperature, such as F51 or C11: ")
convert_temperature(temperature)

