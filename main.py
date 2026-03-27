# Movie Ticket Booking System

movies = [
    {"name": "Interstellar", "time": "10:00 AM", "seats": 20},
    {"name": "Inception", "time": "1:00 PM", "seats": 15},
    {"name": "Avatar", "time": "6:00 PM", "seats": 25},

    # Tollywood Movies
    {"name": "RRR", "time": "11:30 AM", "seats": 30},
    {"name": "Baahubali 2", "time": "2:00 PM", "seats": 25},
    {"name": "Pushpa", "time": "5:00 PM", "seats": 20},

    # Bollywood Movies
    {"name": "Pathaan", "time": "12:30 PM", "seats": 20},
    {"name": "Dangal", "time": "3:30 PM", "seats": 18},
    {"name": "3 Idiots", "time": "7:00 PM", "seats": 22}
]

TICKET_PRICE = 150


def show_movies():
    print("\nAvailable Movies")
    print("------------------------------------------------")

    for i in range(len(movies)):
        m = movies[i]
        print(i + 1, ".", m["name"], "|", m["time"], "| Seats:", m["seats"])


def book_ticket():
    try:
        movie_choice = int(input("\nEnter movie number: ")) - 1

        if movie_choice < 0 or movie_choice >= len(movies):
            print("Invalid movie selection")
            return

        movie = movies[movie_choice]

        print("\nSelected Movie:", movie["name"])
        print("Show Time:", movie["time"])
        print("Available Seats:", movie["seats"])

        tickets = int(input("Enter number of tickets: "))

        if tickets <= 0:
            print("Invalid number of tickets")
            return

        if tickets > movie["seats"]:
            print("Not enough seats available!")
            return

        total_price = tickets * TICKET_PRICE
        print("Total Price: ₹", total_price)

        confirm = input("Confirm booking (y/n): ")

        if confirm.lower() == "y":
            movie["seats"] -= tickets
            print("Booking Successful!")
            print("Remaining Seats:", movie["seats"])
        else:
            print("Booking Cancelled")

    except:
        print("Invalid input")


def main():

    while True:
        print("\n=== MOVIE TICKET BOOKING SYSTEM ===")

        show_movies()

        print("\n1. Book Ticket")
        print("2. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            book_ticket()

        elif choice == "2":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid option")


main()
