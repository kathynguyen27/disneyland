#Kathy Nguyen
#Period: PM
#Disneyland Trip Budget Calculator
#welcoming page for user
print("------------------------------------------")
print("Welcome to the Disneyland Trip Budgeting Calculator")
print("Planning a big trip like this can be hard, but fear not, this program will shape the best fit trip for your budget!")
print("We'll need to collect some information from you first")
print("After learning more about you, we'll be able to calculate your trip cost!")

print("-------------------------------------------")
name = input("What is your name?: ")
number_of_people = int(input("How many people including you will be attending?: "))
number_of_days = int(input("How many days do you guys plan on staying at disneyland?: "))
number_of_nights = int(input("How many nights do you plan on staying at a hotel?: "))
#float is only for decimals
#park prices
park_hopper_price = float(input("What is the Park Hopper ticket price per person?: "))
total_ticket_cost = park_hopper_price * number_of_people
#food
food_cost_per_person = float(input("How much will ONE person spend on food each day?: "))
total_food_cost = food_cost_per_person * number_of_people
#souvenir
souvenir_cost = float(input("How much will ONE person spend on souvenirs?: "))
total_souvenir_cost = souvenir_cost * number_of_people
#hotel
hotel_cost_per_room = float(input("How much does ONE hotel room cost each night?: "))
number_of_hotel_rooms = int(input ("How many hotel rooms will you need?: "))
total_hotel_cost = hotel_cost_per_room * number_of_hotel_rooms * number_of_nights
#driving
one_way_dist = float(input("How many miles away from Disneyland do you live?: "))
vehicle_mpg = float(input("How many miles per gallon does your vehicle get?: "))
#round trip
round_trip_distance = 2*(one_way_dist)
#gas
gas_price = float(input("What is today's price of regular gas per gallon?: "))
gallons_needed = round_trip_distance/vehicle_mpg
total_gas_cost = gallons_needed * gas_price
#disneyland parking
parking_cost = float(input("How much does Disneyland parking cost per day?: "))
total_parking_cost = parking_cost * number_of_days

#final cost
final_trip_cost = park_hopper_price + total_food_cost + total_souvenir_cost + total_hotel_cost + total_gas_cost + total_parking_cost
cost_per_person = final_trip_cost/number_of_people
cost_per_day = cost_per_person/number_of_days

#comparison
trip_budget = float(input("How much money does your group have saved?: "))
budget_difference = trip_budget - final_trip_cost

#RESULT
print("-----------------------------------------------------")
print("Hello,", name, "here are the results for your trip")

print("----------------------TRIP INFO------------------------")
print("Number of people attending: ", number_of_people)
print("Days at Disneyland: ", number_of_days)
print("Hotel Nights: ", number_of_nights)

#to format do f"(whatever u want to say add $ or anything if u want) {variable:,.2f}""
print("--------------TICKET PRICES FOR PARK HOPPERS-------------")
print(f"Ticket Cost Per Person: $ {park_hopper_price:,.2f}")
print(f"Total Ticket Cost: $ {total_ticket_cost:,.2f}")

print("-----------------FOOD + SOUVENIR PRICES------------------")
print(f"Total Food Cost: $ {total_food_cost:,.2f}")
print(f"Total Souvenir Cost: $ {total_souvenir_cost:,.2f}")

print("--------------HOTEL PRICES----------------")
print(f"Total Hotel Cost: $ {total_hotel_cost:,.2f}")

print("------------VEHICLE COST--------------")
print(f"One-Way Distance:  {one_way_dist:,.2f}")
print(f"Round-Trip Distance: {round_trip_distance:,.2f}")
print(f"Vehicle MPG: {vehicle_mpg:,.2f}")
print(f"Gas Price: $ {gas_price:,.2f}")
print(f"Gallons Required: {gallons_needed:,.2f}")
print(f"Total Gas cost: $ {total_gas_cost:,.2f}")
print(f"Parking Cost: $ {parking_cost:,.2f}")
print(f"Total Parking Cost: $ {total_parking_cost:,.2f}")

print("--------------TRIP TOTAL---------------")
print(f"Final Disneyland Trip Cost: $ {final_trip_cost:,.2f}")
print(f"Cost per person: $ {cost_per_person:,.2f}")
print(f"Cost per park day: $ {cost_per_day:,.2f}")

print("--------------BUDGET-----------------")
print(f"Trip Budget: $ {trip_budget:,.2f}")
print(f"Budget Difference: $ {budget_difference:,.2f}")

print("Enjoy your stay at the happiest place on Earth!! Get a picture with Mickey for me!")