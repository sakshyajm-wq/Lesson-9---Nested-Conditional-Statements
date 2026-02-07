print("Select your ride: ")
print("1. Bike")
print("2. Car")
choice = int(input("Enter your choice in number: "))

if (choice == 1):
    print("what type of bike?")
    print("1. scooty\n")
    print("2. scooter\n")
    choice2=int(input("Enter your choice in number:"))
    if choice2==1:
        print("you have selected scooty")
    else:
        print("you have selected scooter")

elif(choice == 2):
    print("what type of car?")
    print("1. Sedan")
    print("2. XUV")
    choice3=int(input("Enter your choice in number: "))

    if choice3==1:
        print("You have selected Sedan")
    else:
        print("You have selected XUV")
else:
    print("Wrong Choice!")