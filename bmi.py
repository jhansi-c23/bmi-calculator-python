#BMI calculator
#ask user to weight in kgs
weight = float(input("Enter your weight in kgs:"))
#ask user to height in meters
height = float(input("Enter your height in meters:"))
bmi = weight/(height**2)
if bmi < 18.5:
    category=" underweight"
elif 18.5 <=bmi < 25:
    category=" normal weight"
elif 25<=bmi <30:
    category=" overweighted"
else:
    category=" obesse"
print(f"Your BMI is:{bmi:.2f}. you are in {category}.")
