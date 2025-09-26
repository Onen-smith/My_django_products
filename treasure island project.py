print('''
****************************************************************
       |             |             |                      |     
 ______|____________.=""_;.________|______________________|_____
|             | ,-"_,=""    ,"=.|                  |            
|_____________|_"=,_0`"-,_       `"=,______________|____________
       |            `"=,_0`"=,_     _`"=,_                |      
_______|_________________;=,_0 "=,_,"_,-="'"=.____________|_____
|             |     _,--", ; `"=,_0,",-"""-,_ ".   |            
|_____________|_,_" ,. .` ` `` ,  `"-._"-._  ". '__|____________
       |        |0`"=._` , "` `; .". ,  "-._"-._; ;       |      
_______|________| ;`-,0`"=,; ." ` '`." \` . "-./__________|_____
|             | |0;    `"-.0`"=._``'` " ,__.--0;   |            
|_____________| | ;     (#) `-,0 `"=. _,--"_0.-;___|____________
____/_____/_____|0;._    "      `".0|0_.--"  ;0;_____/_____/____
/_____/_____/____"=._0--._        ; | ;      ; ;/_____/_____/___
____/_____/_____/_____"=._0--._   ;0|0;      ;0;_____/_____/____
/_____/_____/_____/_____/__"=._0._; | ;_.--"0.--"_/_____/_____/_
____/_____/_____/_____/_____/_____/_____/_____/_____/_____/_____
****************************************************************''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
choice1 = input('You\'re at a cross road, Where do you want to go? Type "left" or "right".\n').lower()
if choice1 == "left":
   choice2 = input('You\'ve come to a lake. There is an island in the middle of the lake. Type "wait" to wait for a boat. Type "swim" to swim across.\n').lower()
   if choice2 == "wait":
       choice3 = input("You arrived at the island unharmed. There is a house with 3 doors. One red, one yellow and one blue. Which colour do you choose?\n")
       if choice3 == "red":
           print("It's is a room full of fire. Game over")
       elif choice3 == "yellow":
           print("You found the treasure! You Win!")
       elif choice3 == "blue":
           print("You enter a room of beasts. Game Over.")
       else:
           print("You chose a door that doesn't exist. Game Over.")
   else:
       print("You got attached by an anger trout. Game Over")
else:
    print("You fell into a hole. Game Over")


