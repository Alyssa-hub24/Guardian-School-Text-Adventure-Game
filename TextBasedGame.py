# Alyssa MacDonald

def show_instructions():
    """Prints instructions about the game and Command Prompts"""
    print("--Guardian Attacking the School Game--")
    print("The Guardian has taken your friend hostage. It is up to you to collect your friends and items to defeat the Guardian.")
    print("Collect 8 items to defeat the Guardian, or it takes over the school!")
    print("Move commands: go South, go North, go East, go West, or exit")
    print("Add to Inventory: get 'item name'")

def show_status(current_room, inventory, rooms):
    """Print the player's current status: current location, inventory, and items in rooms"""
    print(f"\nYou are in the {current_room}")
    print(f"Inventory: {inventory}")

    if rooms[current_room]["Item"] is not None and rooms[current_room]["Item"] not in inventory:
        print(f"You see a {rooms[current_room]['Item']}")

    print("---------------------------")

# Main Branching Code for Player's "go" Command and "get" Command
def main():
    """Handles the main game loop, and handles the players inventory matching and movement"""
    # Main Dictionary for Room Items and Directional Room Connections
    rooms = {
	    "Main Entrance": {"East": "Dining Hall", "Item": None},
	    "Dining Hall": {"West": "Main Entrance", "North": "Music Room", "East": "Hallway", "South": "Theater", "Item": "Flashlight"},
	    "Music Room": {"South": "Dining Hall", "West": "Courtyard", "East": "Library", "Item": "Staff"},
	    "Courtyard": {"East": "Music Room", "North": "Garden", "Item": "Owl"},
	    "Garden": {"South": "Courtyard", "Item": "Lindsey"},
	    "Library": {"West": "Music Room", "Item": "Lewis"},
	    "Hallway": {"West": "Dining Hall", "North": "Kitchen", "Item": "Book"},
	    "Kitchen": {"South": "Hallway", "Item": "Leo"},
	    "Theater": {"North": "Dining Hall", "East": "Backstage", "Item": "Lucy"},
	    "Backstage": {"Item": "Guardian!"}
    }

    # Tracking Variables for Current Room and Inventory
    current_room = "Main Entrance"
    inventory = []
    game_running = True

    show_instructions()

    # Main Game Loop
    while game_running:
        # Main Win/Loss Checking Item System when Player Enters the Villain Room
        if current_room == "Backstage":
            if len(inventory) == 8:
                print("\nYou confront the Guardian, and it reveals it is your friend Oliver!")
                print("With the power of your friends and your objects, you take down the Guardian (aka: Oliver) and save him.")
                print("Together you all walk out as a stronger group!")
                print("Congratulations! You have saved the school and your friend!")
            else:
                print("\nYou enter the room with the Guardian. The Guardian spots you! And reveals it is in fact your friend Oliver.")
                print("GAME OVER: The Guardian has taken over the school!")
            game_running = False
            break

        show_status(current_room, inventory, rooms)

        user_input = input("Enter your move: ")
        words = user_input.split()

        if user_input.lower() == "exit":
            print("Thanks for playing the game. Hope you enjoyed it!")
            break

        # Player Input Validation for Different Word Lengths
        if len(words) < 2:
            print("Invalid input!")
        else:
            command = words[0].lower()
            target_direction = " ".join(words[1:]).capitalize()

            if command == "go":
                if target_direction in rooms[current_room]:
                    current_room = rooms[current_room][target_direction]
                else:
                    print("You can't go that way!")

            elif command == "get":
                if rooms[current_room]["Item"] is not None and target_direction == rooms[current_room]["Item"]:
                    if target_direction in inventory:
                        print(f"You already have {target_direction} in your inventory")
                    else:
                        inventory.append(target_direction)
                        print(f"{target_direction} retrieved!")
                else:
                    print(f"Can't get {target_direction}!")
            else:
                print("Invalid command!")

if __name__ == "__main__":
    main()
