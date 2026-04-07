#printing some ascii code as a title for the game and some
#instructions for the user to choose a door to open
print("""
████████╗██████╗░██╗░░░██╗░██████╗██╗░░░██╗██████╗░███████╗
╚══██╔══╝██╔══██╗██║░░░██║██╔════╝██║░░░██║██╔══██╗██╔════╝
░░░██║░░░██████╔╝██║░░░██║╚█████╗░██║░░░██║██████╔╝█████╗░░
░░░██║░░░██╔══██╗██║░░░██║░╚═══██╗██║░░░██║██╔══██╗██╔══╝░░
░░░██║░░░██║░░██║╚██████╔╝██████╔╝╚██████╔╝██║░░██║███████╗
░░░╚═╝░░░╚═╝░░╚═╝░╚═════╝░╚═════╝░░╚═════╝░╚═╝░░╚═╝╚══════╝

██╗░░██╗██╗░░░██╗███╗░░██╗████████╗
██║░░██║██║░░░██║████╗░██║╚══██╔══╝
███████║██║░░░██║██╔██╗██║░░░██║░░░
██╔══██║██║░░░██║██║╚████║░░░██║░░░
██║░░██║╚██████╔╝██║░╚███║░░░██║░░░
╚═╝░░╚═╝░╚═════╝░╚═╝░░╚══╝░░░╚═╝░░░
      Welcome to my isalnd!
      There are two doors in front of you. a red door and a blue door
      """)
door_options = input("Which door do you want to open? red or blue? \n").lower()
if door_options == "red":
    print(f"""You opened the {door_options} door, 
          Great! you now entered a room.
          you found three boxes: white box, black box, and yellow box.""")
    box_options = input("Which box do you want to open? white, black, or yellow? \n").lower()
    if box_options == "white":
        print(f"Opps! you opened the {box_options} box which is filled with snakes! Game over") 
    elif box_options == "black":  
        print(f"you opened the {box_options} box which is filled with spiders! Game over") 
    elif box_options == "yellow":
        print(f"Congratulations! you opened the {box_options} box which contains the treasure, you win!")
         
    else:    print(f"You chose {box_options} which is not an invalid option, try again!")
        
elif door_options == "blue":
    print(f"""Oops, You chose the {door_options} which is the crocodile door.
          Game over!""")  
elif door_options == "yellow":
    print(f"You chose the {door_options} which is the treasure door. Game over!")
else: print (f"You chose {door_options} which is not an invalid option, try again!")

