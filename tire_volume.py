# Enhancement: After calculating the tire volume, the program asks the user 
# if they want to buy tires. If they answer "yes", it requests their phone 
# number and stores both the tire details and the phone number in volumes.txt.

import math
from datetime import datetime

w = int(input("Enter the width of the tire in mm (ex 205): "))
a = int(input("Enter the aspect ratio of the tire (ex 60): "))
d = int(input("Enter the diameter of the wheel in inches (ex 15): "))

v = (math.pi * w**2 * a * (w * a + 2540 * d)) / 10000000000
print(f"The approximate volume is {v:.2f} liters")

current_date = datetime.now()

response = str(input("Would you like to buy a Tire? (yes/no): ")).lower()

if response == "yes" or response == "y":
    phone = input("Please enter your phone number: ")

    with open("volumes.txt", "at") as volumes_file:
        print(f"Client", file=volumes_file)
        print(f"The Date was:{current_date:%Y-%m-%d}, Width:{w}, Aspect Ratio:{a}, Diameter:{d}, Volume:{v:.2f}, Phone {phone}", file=volumes_file)
    print("Thank you for your purchase! We will contact you soon.")

else:
    with open("volumes.txt", "at") as volumes_file:
            print(f"Not client", file=volumes_file)
            print(f"The Date was:{current_date:%Y-%m-%d}, Width:{w}, Aspect Ratio:{a}, Diameter:{d}, Volume:{v:.2f}", file=volumes_file)
    print("Thank you for using the tire volume calculator.")