movies_buy_price ={"Avatar: The way of water": 1000,
    "Mahavtar Narsimha:": 800,
    "Coolie": 900,
    "Saiyaraa": 20,
    "Fantastic 4": 1450,
    "Openheimer": 1240,
    "Doomsday": 2000,
    "Final Destination: Bloodlines": 4000,
    "Moana 2": 1500
} 

movies_rent_price = {
    "Avatar: The way of water": 1000/2,
    "Mahavtar Narsimha:": 800/2,
    "Coolie": 900/2,
    "Saiyaraa": 20/2,
    "Fantastic 4": 1450/2,
    "Openheimer": 1240/2,
    "Doomsday": 2000/2,
    "Final Destination: Bloodlines": 4000/2,
    "Moana 2": 1500/2
}

sr_no = {
    "1" : "Avatar: The way of water",
    "2" : "Mahavtar Narsimha:",
    "3" : "Coolie",
    "4" : "Saiyaraa",
    "5" : "Fantastic 4",
    "6" : "Openheimer",
    "7" : "Doomsday",
    "8" : "Final Destination: Bloodlines",
    "9" : "Moana 2"
}

j = 1
for i in movies_rent_price:
    print(f"{j}. {i}")
    j += 1


print()

while True:
    movie_inp = input("Enter the movie sr no. in which you are interested: ")
    if movie_inp in sr_no:
        break
    else:
        print("Invalid Input!")
        movie_inp = input("Enter the movie sr no. in which you are interested")

print()

while nav_inp != "1" or "2" or "3" or "q":
    nav_inp = input('''Navigation Menu:-
1 for movie buying price
2 for movie renting price
3 for both renting and buying price
q for quitting navigation menu

Enter here: ''')

    if nav_inp == "q":
        break

    elif nav_inp == "1":
        print(f"Buying price of {sr_no[movie_inp]} is {movies_buy_price[sr_no[movie_inp]]}")
        print()

    elif nav_inp == "2":
        print(f"Renting price of {sr_no[movie_inp]} is {movies_rent_price[sr_no[movie_inp]]}")
        print()

    elif nav_inp == "3":
        print(f"Buying price of {sr_no[movie_inp]} is {movies_buy_price[sr_no[movie_inp]]}\nRenting price of {sr_no[movie_inp]} is {movies_rent_price[sr_no[movie_inp]]}")
        print()
    
    else:
        print("Invalid Input!")
        nav_inp = input('''Navigation Menu:-
1 for movie buying price
2 for movie renting price
3 for both renting and buying price
q for quitting navigation menu

Enter here: ''')

    quit_inp = input("Do you want to quit?\nEnter (y/n): ")
    print()
    
    while quit_inp != "y" or "yes" or "n" or "no":
        print("Invalid Input!")
        quit_inp = input("Do you want to quit?\nEnter (y/n)")

        if quit_inp == "y":
            break

        elif quit_inp == "n":
            j = 1
            for i in movies_rent_price:
                print(f"{j}. {i}")
                j += 1
            print()
    
        while True:
            movie_inp = input("Enter the movie sr no. in which you are interested: ")
            if movie_inp in sr_no:
                break
            else:
                print("Invalid Input!")
                movie_inp = input("Enter the movie sr no. in which you are interested")
