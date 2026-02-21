print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
print("You're at a cross road.where do you want to go?")
user_input=input('       Type "left" or "right"      \n')
if user_input=="left" or user_input=="LEFT"or user_input== "Left":
    print("you've come to a lake.There is an island in the middle of the lake.\n")
    next_input= input('     Type "Wait" to wait for a boat.Type "Swim" to swim across. \n')
    if next_input=="WAIT" or next_input== "Wait" or next_input=="wait":
        color_input=input("WHich door You want to open now? Red,Blue or Yellow...\n")
        if color_input == "RED"or color_input == "Red"or color_input =="red":
            print("Game Over!")
        elif color_input=="BLUE" or color_input=="Blue" or color_input=="blue":
            print("Game Over!")
        elif color_input=="YELLOW"or color_input=="Yellow"or color_input=="yellow":
            print("You are the first winner in this Game Congratulations!!!...")
        else:
            print("INVALID INPUT.")
    elif next_input=="SWIM"or  next_input=="Swim "or  next_input== "swim":
        print("Game Over!")
    else:
        print("INVALID INPUT!")

elif user_input=="RIGHT"or user_input=="Right"or user_input=="right":
    print("Game Over!")
else:
    print("Invalid Input..! Try again...")

