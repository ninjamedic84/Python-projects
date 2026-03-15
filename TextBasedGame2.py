#Christopher Garman

#The dictionary links a room to other rooms.
rooms = {
        'Garden': {'East': 'Dining Hall'},
        'Dining Hall': {
            'North': 'War Room', 'East': 'Throne Room' , 'West': 'Garden' , 'South': 'Training Hall'
            , 'item': 'Shurikan'},
        'War Room': {'East': 'Library' , 'South': 'Dining Hall' , 'item': 'Ninja mask'},
        'Library': {'West': 'War Room' , 'item': 'Clan head band'},
        'Training Hall': {'East': 'Armory' , 'North': 'Dining Hall' , 'item': 'Ninja shoes'},
        'Armory': {'West': 'Training Hall' , 'item': 'Ninja armor'},
        'Throne Room': {'West: Dining Hall' , 'North: Shogun"s Room' , 'item' 'Katana'},
        'Shogun"s Room': {'South': 'Throne Room'}
}


#starting the player off in the Garden
current_room = 'Garden'
#starting message
print("Greetings Ninja. The evil Shogun has cast the village into turmoil. You have to bring an end to his evil ways ")
print("You need to make your way through the Shogun's castle and gather your equipment")
print("before making your way to the Shogun's room.")
print("Good luck Ninja!")

#gameplay loop
while current_room != 'exit':
    print(f"You are in {current_room}")

    #handling the movement command and extracting the direction
    command = input("Enter a command (go North , East , South, West , or exit)")
    if command == 'exit':
        current_room = 'exit'
        print("Thank you for playing, have a nice day!")

    elif command.startswith('go '):
        direction = command[3:]

      # Check if the direction is a valid direction
    if direction not in ['North', 'South', 'East', 'West']:
        print(f"{direction} is not a valid direction. Please enter North, South, East, or West.")

        #moving to a new room
    elif direction in rooms[current_room]:
            current_room = rooms[current_room][direction]

    #if the player cant go that direction
    else:
        print(f"You can't go {direction} from here.")
else:
    #Invalid command
    print("Invalid command. Please enter a valid command such as 'go North'.")