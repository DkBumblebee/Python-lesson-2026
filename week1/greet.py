def introduce(name, age):
    print(f'My name is {name} and I am {age} years old.')

introduce('Thabo', 22)
introduce('Lerato', 19)
introduce("John", 36)

u_name = input("First Name? ")
u_age = int(input("Age: "))

introduce(u_name, u_age)

