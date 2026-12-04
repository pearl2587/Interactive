celsius_input = 18.5

degree_f = celsius_input * 1.8 + 32
degree_k = celsius_input + 273.15

print("Welcome to the Temperature Converter!")
print("The temperature you have entered is", celsius_input, "degree Celsius.")
print("Converted Temperatures:")
print(celsius_input, "degree Celsius is equal to", round(degree_f, 2), "Fahrenheit.")
print(celsius_input, "degree Celsius is equal to", round(degree_k, 2), "Kelvin.")
print("Thank you for using the Temperature Converter!")
