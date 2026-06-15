# Build a Personal Profile Calculator in Python that
def main():
    #Asks the user for: name, age, height (meters), weight (kg), and birth year
    name = input("What is you name? ")
    age = int(input("How old are you "))
    height = float(input("What is your height in meters? "))
    weight = float(input("What is your weight in kg? "))
    birth_year = int(input("What is your birth year? "))
    
    # Calculate BMI
    user_bmi = bmi(weight, height)
    
    # Calculate years till 100
    years = calculate_years(age)
    
    # print result
    print()
    print("-" * 40)
    print(f"User Profile: ")
    print("-" * 40)
    print()

    #Print the user's name, age, etc.
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Height: {height} m")
    print(f"Weight: {weight} kg")
    print(f"Birth Year: {birth_year}")
    print(f"BMI: {user_bmi:.2f}")    
    print(f"It will take  {years} years to reach 100.")

    print("\n", "#" * 40)


# Function to calculate BMI (weight / height²)
def bmi(weight, height):
    return weight / (height ** 2)

# Number of years till 100
def calculate_years(age):
    return 100 - age


# Dont forget to call the main function
main()



 

