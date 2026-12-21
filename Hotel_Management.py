# THE GRAND HOTELS AND RESORTS
# Hotel Management System

rooms = {
    101: ["Single", 2000, True],
    102: ["Double", 3000, True],
    103: ["Deluxe", 4500, True],
    104: ["Suite", 6000, True],
    105: ["Single", 2000, True]
}

restaurant_menu = {
    "Pizza": ["Main Course", 250],
    "Burger": ["Fast Food", 150],
    "Pasta": ["Main Course", 200],
    "Coffee": ["Beverages", 100],
    "Ice Cream": ["Dessert", 120]
}

spa_services = {
    "Body Massage": ["Relaxing full body massage", 1500],
    "Hair Spa": ["Hair treatment and care", 800],
    "Facial": ["Skin care treatment", 1000]
}

events = [
    "New Year Party",
    "Live Music Night",
    "Wedding Celebration",
    "Birthday Party"
]

bookings = {}
feedbacks = []


# MAIN MENU
def display_main_menu():
    print("\n===== THE GRAND HOTELS AND RESORTS =====")
    print("1. List Rooms")
    print("2. View Restaurant Menu")
    print("3. Spa and Salon Services")
    print("4. Upcoming Events")
    print("5. Book a Room")
    print("6. Cancel a Booking")
    print("7. Hotel Information")
    print("8. Submit/View Feedback")
    print("9. Exit")

    return input("Enter your choice (1-9): ")


# 1. LIST ROOMS
def list_rooms():
    print("\n--- ROOM DETAILS ---")
    print("Room    Type       Price       Status")
    print("-" * 45)

    for room, details in rooms.items():
        status = "Available" if details[2] else "Occupied"
        print(room, "  ", details[0], "   Rs.", details[1],
              "   ", status)


# 2. RESTAURANT MENU
def view_restaurants():
    print("\n--- THE ORCHIDS RESTAURANT MENU ---")

    for item, details in restaurant_menu.items():
        print(item, "-", details[0], "- Rs.", details[1])

    total = 0

    while True:
        item = input("\nEnter item name (or 'back'): ").title()

        if item == "Back":
            break

        if item in restaurant_menu:
            try:
                qty = int(input("Enter quantity: "))

                if qty <= 0:
                    print("Quantity must be positive.")
                    continue

                price = restaurant_menu[item][1]
                amount = price * qty
                total += amount

                print(qty, "x", item, "= Rs.", amount)

            except ValueError:
                print("Enter a valid quantity.")

        else:
            print("Item not available.")

    if total > 0:
        print("\nYour Total Bill: Rs.", total)
        print("Enjoy your meal!")


# 3. SPA AND SALON
def spa_and_salon():
    print("\n--- SPA AND SALON SERVICES ---")

    for name, details in spa_services.items():
        print(name, "-", details[0], "- Rs.", details[1])

    service = input("\nEnter service name (or 'back'): ").title()

    if service == "Back":
        return

    if service in spa_services:
        print(service, "booked successfully!")
    else:
        print("Service not available.")


# 4. UPCOMING EVENTS
def upcoming_events():
    print("\n--- UPCOMING EVENTS ---")

    for event in events:
        print("-", event)

    event_name = input("\nEnter event name to book (or 'back'): ").title()

    if event_name == "Back":
        return

    if event_name in events:
        print(event_name, "booked successfully!")
    else:
        print("Event not found.")


# 5. BOOK A ROOM
def book_room():
    list_rooms()

    try:
        room = int(input("\nEnter room number to book: "))

        if room in rooms:
            if rooms[room][2]:
                name = input("Enter customer name: ")

                rooms[room][2] = False
                bookings[room] = name

                print("Room", room, "booked successfully!")
                print("Customer Name:", name)

            else:
                print("Room is already occupied.")

        else:
            print("Room not found.")

    except ValueError:
        print("Invalid room number.")


# 6. CANCEL BOOKING
def cancel_booking():
    try:
        room = int(input("Enter room number to cancel: "))

        if room in bookings:
            print("Booking of", bookings[room], "cancelled.")

            del bookings[room]
            rooms[room][2] = True

        else:
            print("No booking found for this room.")

    except ValueError:
        print("Invalid room number.")


# 7. HOTEL INFORMATION
def hotel_information():
    print("\n--- HOTEL INFORMATION ---")
    print("Name: THE GRAND HOTELS AND RESORTS")
    print("Location: Ballard Estate, Mumbai, India")
    print("Contact: +919853643526")
    print("Amenities: Pool, Gym, Wi-Fi, Room Service")
    print("Rating: 4.5 Stars")


# 8. FEEDBACK SYSTEM
def feedback_system():
    print("\n1. Submit Feedback")
    print("2. View Feedback")

    choice = input("Enter your choice: ")

    if choice == "1":
        feedback = input("Enter your feedback: ")

        if feedback.strip():
            feedbacks.append(feedback)
            print("Feedback submitted successfully!")
        else:
            print("Feedback cannot be empty.")

    elif choice == "2":
        print("\n--- CUSTOMER FEEDBACK ---")

        if feedbacks:
            for i, feedback in enumerate(feedbacks, 1):
                print(i, ".", feedback)
        else:
            print("No feedback available.")

    else:
        print("Invalid choice.")


# MAIN FUNCTION
def main():
    while True:
        choice = display_main_menu()

        if choice == "1":
            list_rooms()

        elif choice == "2":
            view_restaurants()

        elif choice == "3":
            spa_and_salon()

        elif choice == "4":
            upcoming_events()

        elif choice == "5":
            book_room()

        elif choice == "6":
            cancel_booking()

        elif choice == "7":
            hotel_information()

        elif choice == "8":
            feedback_system()

        elif choice == "9":
            print("\nThank you for visiting!")
            print("THE GRAND HOTELS AND RESORTS")
            break

        else:
            print("Invalid choice. Please try again.")


# PROGRAM EXECUTION
if __name__ == "__main__":
    main()