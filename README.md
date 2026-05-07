# BMI Calculator

# Ask user for weight in kilograms
weight = float(input("Enter your weight in kgs: "))

# Ask user for height in meters
height = float(input("Enter your height in meters: "))

# Calculate BMI
bmi = weight / (height ** 2)

# Check BMI category
if bmi < 18.5:
    category = "Underweight"
elif 18.5 <= bmi < 25:
    category = "Normal weight"
elif 25 <= bmi < 30:
    category = "Overweight"
else:
    category = "Obese"

# Display result
print(f"Your BMI is: {bmi:.2f}. You are in the {category} category.")
