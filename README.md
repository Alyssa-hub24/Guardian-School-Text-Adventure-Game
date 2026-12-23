# Guardian-School-Text-Adventure-Game
A Python based adventure game where players navigate rooms, gather items and allies, and rescue their friend.

- **[View Full Python Application Script (`TextBasedGame.py`)](./TextBasedGame.py)**

**Project Summary**

Guardian Attacking the School is a command-line text adventure game built in Python. Players navigate across ten connected school locations, such as the Dining Hall, Music Room, Courtyard, Library, and Theater, to collect four key objects (Flashlight, Staff, Owl, and Book) and recruit four friends (Lindsey, Lewis, Leo, and Lucy) before entering Backstage to confront the Guardian and save their friend Oliver.

**Implementation of the Code**

To keep the program organized and scalable, I structured the school map as a nested Python dictionary (rooms) that maps directional exits (North, South, East, West) and room-specific items and allies. I modularized the interface with helper functions (show_instructions() and show_status()) and built a while game loop in main() using an if __name__ == "__main__": entry point. Player commands are parsed and normalized using string splitting (split()), .lower(), and .capitalize() to validate multi-word go and get commands, prevent duplicate entries in the inventory list, and evaluate win/loss conditions when reaching Backstage.

**Transferable Skills & Maintainability**

Developing this project strengthened my understanding of core Python programming fundamentals, including nested data structures, string parsing, loop control, and defensive input validation. I learned the value of coding within a game-based adventure model centered on various loops and if/else structures. I focused on descriptive variable names throughout the program so other developers can easily read, maintain, and improve the application.


**Main Python Code Used for Data Collection & Game Logic**

- Main nested dictionary mapping system & player state:

```sql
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
    ```

    - Main input validation, duplicate prevention & win/loss validation system:

    ```sql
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
```
