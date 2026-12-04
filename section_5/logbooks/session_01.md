Task: Practical 5, section 0 group markdown file for session 1.

I am working on temperature_converter.py as contribution to the group work.

I stored 18.5 in celsius_input. I did not use input for this one. The number is just in the file.

degree_f = celsius_input * 1.8 + 32. The multiply happens first, so 18.5 * 1.8 is 33.3, then I add 32 and get 65.3.

degree_k = celsius_input + 273.15, which is 291.65.

After that I printed the lines from the practical. I put round(degree_f, 2) and round(degree_k, 2) in the print so it only shows two decimal places.

This is what it prints.

```
Welcome to the Temperature Converter!
The temperature you have entered is 18.5 degree Celsius.
Converted Temperatures:
18.5 degree Celsius is equal to 65.3 Fahrenheit.
18.5 degree Celsius is equal to 291.65 Kelvin.
Thank you for using the Temperature Converter!
```
