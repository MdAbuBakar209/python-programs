# temperature_converter.py (Improved Version)

print("Temperature Converter")

temp = float(input("Enter temperature: "))
unit = input("Enter unit (C for Celsius, F for Fahrenheit): ").upper()

if unit == "C":
    converted_temp = (temp * 9/5) + 32
    print(f"Temperature in Fahrenheit: {converted_temp}")
elif unit == "F":
    converted_temp = (temp - 32) * 5/9
    print(f"Temperature in Celsius: {converted_temp}")
else:
    print("Invalid unit. Please enter 'C' for Celsius or 'F' for Fahrenheit.")