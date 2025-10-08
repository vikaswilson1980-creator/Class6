weight=float(input("Enter weight in kg:"))
height=float(input("Enter height in cm:"))
BMI=weight/(height/100)**2
print("Your BMI is:",BMI)
if(BMI<=18.4):
    print("You are under weight")
elif(BMI<=24.9):
    print("You are healthy")
elif(BMI<=29.9):
    print("You are over weight")
elif(BMI<=34.9):
    print("You are sevearly over weight")
elif(BMI<=39.9):
    print("You are Obese")
else:
    print("You are sevearly obese")