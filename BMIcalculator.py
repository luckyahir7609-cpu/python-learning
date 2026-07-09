name = input("Enter your name: ")
weight = float(input("Enter your weight(kg):"))
height = float(input("Enter your height(m):"))

BMI = weight / (height * height)
print(name)
print("BMI: ",BMI)

if BMI<=18.5:
    print("underweighted")
elif BMI<=25:
    print("normal weight")
elif BMI<=30:
    print("overweight")
elif BMI>30:
    print("obese")
