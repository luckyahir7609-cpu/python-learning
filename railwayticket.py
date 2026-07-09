# Railway Ticket Booking System

name = input("Enter your name: ")
age = int(input("Enter your age: "))
destination = input("Enter destination (Delhi/Mumbai/Jaipur): ").lower()

# Check destination
if destination == "delhi" or destination == "mumbai" or destination == "jaipur":

    ticket = input("Enter ticket class (Sleeper/AC): ").lower()

    # Ticket Price
    if ticket == "sleeper":
        price = 500

    elif ticket == "ac":
        price = 1200

    else:
        print("Invalid Class")
        exit()

    # Discount
    if age < 5:
        discount = price
        print("Free Ticket")

    elif age >= 5 and age <= 17:
        discount = price * 0.50

    elif age >= 60:
        discount = price * 0.30

    else:
        discount = 0

    final_price = price - discount
    # Calculate final price

food = input("Do you want food? (yes/no): ").lower()

if food == "yes":
    final_price = final_price + 200

    print("Final Fare:", final_price)

    print("\n========== RAILWAY TICKET ==========")
    print("Passenger :", name)
    print("Destination :", destination.title())
    print("Class :", ticket.title())
    print("Original Fare : ₹", price)
    print("Discount : ₹", discount)
    print("Final Fare : ₹", final_price)
    print("===================================")

else:
    print("Sorry! We don't travel to this destination.")
    
