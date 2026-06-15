def calculate_bmi(weight, height):
    bmi =  weight/ (height ** 2)
    return bmi

w = float(input("Enter weight in kg: "))
h = float(input("Enter height in meters: "))
my_bmi = calculate_bmi(w, h)
print(f"Your BMI is {my_bmi:.2f}")

