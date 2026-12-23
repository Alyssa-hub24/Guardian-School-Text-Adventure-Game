# Guardian-School-Text-Adventure-Game
A Python based adventure game where players navigate rooms, gather items and allies, and rescue their friend.

**Project Summary**

Guardian Attacking the School is a command-line text adventure game built in Python. Players navigate across ten connected school locations, such as the Dining Hall, Music Room, Courtyard, Library, and Theater, to collect four key objects (Flashlight, Staff, Owl, and Book) and recruit four friends (Lindsey, Lewis, Leo, and Lucy) before entering Backstage to confront the Guardian and save their friend Oliver.

**Implementation of the Code**

To keep the program organized and scalable, I structured the school map as a nested Python dictionary (rooms) that maps directional exits (North, South, East, West) and room-specific items and allies. I modularized the interface with helper functions (show_instructions() and show_status()) and built a while game loop in main() using an if __name__ == "__main__": entry point. Player commands are parsed and normalized using string splitting (split()), .lower(), and .capitalize() to validate multi-word go and get commands, prevent duplicate entries in the inventory list, and evaluate win/loss conditions when reaching Backstage.

**Transferable Skills & Maintainability**

Developing this project strengthened my understanding of core Python programming fundamentals, including nested data structures, string parsing, loop control, and defensive input validation. I learned the value of coding within a game-based adventure model centered on various loops and if/else structures. I focused on descriptive variable names throughout the program so other developers can easily read, maintain, and improve the application.
