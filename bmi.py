weight_in_pounds = float(input("Weight in pounds: "))
height_in_inches = float(input("Height in inches: "))

weight_in_kilogram = weight_in_pounds * 0.45359237
height_in_meters = height_in_inches * 0.0254 

bmi = weight_in_kilogram / height_in_inches**2

if bmi < 18.5:
    interpretation = "Underweight"
elif 18.5 <= bmi < 25.0:
    interpretation = "Normal"
elif 25.0 <= bmi < 30.0:
    interpretation = "Overweight"
else:
    interpretation = "Obese"

print(f"Interpretation: {interpretation}")