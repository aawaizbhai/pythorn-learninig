# Temperature conversion program 

unit = input("Is the temperature in celcius or fahrenheit (C OR F)?: ")
temp = float(input("Enter the Temperature: "))

if unit == "F":
    temp = (temp - 32) * (5 / 9)
    unit = "C"
    print(f"{round(temp, 2)}°{unit}")
elif unit =="C":
    temp = temp * 9/5 + 32
    unit = "F"
    print(f"{round(temp, 2)}°{unit}")
else:
    print(f"{unit} is an invalid unit of measurement")