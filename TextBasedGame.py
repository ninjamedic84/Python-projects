#Christopher Garman

def show_intro(player_name=None):
    print('\nWelcome Ninja', player_name + '!', '\n', '------------------------------', '\n',
          '*** STORYLINE ***', '\n',
          'Your village is in peril and needs your help. ', '\n',
          'The evil Daimyo has brought a reign of terror to our village and others like it ', '\n',
          'and you must stop him. To do so you must retrieve all your equipment from his castle,  ', '\n',
          'before making your way to his bedroom. Good luck Ninja!', '\n')

def show_instructions():
    print('------------------------------', '\n', '*** INSTRUCTIONS ***', '\n',
          'To move about, type commands: go South, go North, go East, go West', '\n',
          'To add an item to your inventory, type: get "item name" (without quotes)', '\n',
          'To get the current game status, type: status', '\n',
          'To show the instructions again, type: instructions', '\n',
          'To quit the game, type: exit', '\n', '------------------------------')

def game_start():
    print('*** GAME START ***')

def move_between_rooms(current_room, move, rooms):
    current_room = rooms[current_room][move]
    return current_room

def get_item(current_room, rooms, inventory):
    inventory.append(rooms[current_room]['item'])
    del rooms[current_room]['item']

def main():
    # dictionary of connecting rooms with items
    rooms = {
        'Secret Tunnel': {'South': 'Garden'},
        'Garden': {'North': 'Secret Tunnel' , 'East': 'Dining Hall' , 'item': 'Katana'},
        'Dining Hall': {
            'North': 'War Room', 'East': 'Throne Room' , 'West': 'Garden' , 'South': 'Training Hall'
            , 'item': 'Shurikan'},
        'War Room': {'East': 'Library' , 'South': 'Dining Hall' , 'item': 'Ninja Mask'},
        'Library': {'West': 'War Room' , 'item': 'Clan Head Band'},
        'Training Hall': {'East': 'Armory' , 'North': 'Dining Hall' , 'item': 'Ninja Shoes'},
        'Armory': {'West': 'Training Hall' , 'item': 'Ninja Armor'},
        'Throne Room': {'West: Dining Hall'},
    }

    # list for storing player inventory
    inventory = []
    # starting room
    current_room = 'Secret Tunnel'
    # set player name
    player_name = input("Enter your name, Ninja: ")
    # show intro
    show_intro(player_name)
    # show instructions
    show_instructions()
    #game start
    game_start()

    while True:
        #when player encounters the Daimyo
        if current_room == 'Throne Room':
            #winning
            if len(inventory) == 6:
                print('You have defeated the Daimyo and saved the village. '
                      'Your ancestors would be proud!'
                      'Thank you, Ninja', player_name + '!')
                break
            #losing
            else:
                print('The Daimyo has captured you and thrown you in the dungeon')
                print('Because of your failure our village is doomed')
                print('Hopefully another Ninja will rise up to challenge the Daimyo', player_name + '.')
                break
        #current room, inventory
        print('You are in the ' + current_room)

        if not inventory:
            print('You do not have any items in your inventory.')
        else:
            print('Your inventory contains:', ', '.join(inventory))

        #if there is an item in the room
        if current_room != 'Daimyo\'s room' and 'item' in rooms[current_room].keys():
            print('You found the {}, let\'s equip it.'.format(rooms[current_room]['item']))
        print('------------------------------')
        #move
        move = input('Enter your next move: ').title().split()

        # move to a new room
        if len(move) >= 2 and move[1] in rooms[current_room].keys():
            current_room = move_between_rooms(current_room, move[1], rooms)
            continue
        # to equip an item
        elif len(move[0]) == 3 and move[0] == 'Get' and ' '.join(move[1:]) in rooms[current_room]['item']:
            print('You picked up the {}'.format(rooms[current_room]['item']))
            get_item(current_room, rooms, inventory)
            continue
        #to show status
        elif move == ['Status']:
            continue
        #to show instructions
        elif move == ['Instructions']:
            show_instructions()
            continue
        # to quit game
        elif move == ['Exit']:
            print('You have dishonored your ancestors,', player_name + '.')
            break
        # invalid command
        else:
            print('Invalid command, please try again')



main()