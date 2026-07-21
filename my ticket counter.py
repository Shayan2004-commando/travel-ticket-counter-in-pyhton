#My Ticket Counter
#This program will calculate the total cost of tickets purchased based on the number of tickets and the price per ticket.

#Get the number of tickets from the user
num_tickets = int(input("Enter the number of tickets you want to purchase: "))

#Get the price per ticket from the user
price_per_ticket = float(input("Enter the price per ticket: "))

#Calculate the total cost
total_cost = num_tickets * price_per_ticket

#Display the total cost
print(f"The total cost of your tickets is: ${total_cost:.2f}")

location = input("Enter your location: ")
print(f"Your location is: {location}")

departure_date = input("Enter your departure date (YYYY-MM-DD): ")
print(f"Departure Date: {departure_date}")

return_date = input("Enter your return date (YYYY-MM-DD): ")
print(f"Return Date: {return_date}")

print(f"Your return date is: {return_date}")

#all information is collected and displayed to the user.    
print("Thank you for using the ticket counter program!")

