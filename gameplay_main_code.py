import random

name = input("Enter your name: ")
print("----------------Snake Water Gun game begins---------------------")
print(f"----------------Player 1: {name} VS Player 2: Computer----------")

choice_mapping = {"s":1 , "w":2 , "g":3}               # dict for number mapping
choice_mapping_inverse = {1:"Snake",2:"Water",3:"Gun"} # dict for choice mapping

total_matches = 0
no_of_wins = 0
no_of_losses = 0

# calculating the result (0 = draw, 1 = user wins, -1 = comp wins )
def result_mapping(choice1,choice2):
    if(choice1 == choice2):      
        return 0                                 #draw
    elif(choice1==1 and choice2==2) or (choice1==2 and choice2==3) or (choice1==3 and choice2==1):
        return 1
    else:
        return -1

while True:

    # taking user input 
    user_choice = input("Select your choice.\nSnake(s) , Water(w) , Gun(g) , Quit(q):\n").lower()

    # converting user inputs into number codes
    if(user_choice == "q"):
        print("\n")
        break
      
    elif(user_choice not in ["s","w","g"]):
        print("Enter valid choice")
        continue
      
    else:
        # generating computer choice after validating user input
        computer_choice = random.choice(["s","w","g"])

        user_choice_number = choice_mapping[user_choice]
        computer_choice_number = choice_mapping[computer_choice]


    # reverse mapping to display the choices of user and computer
    print(f"You chose {choice_mapping_inverse[user_choice_number]}")
    print(f"Computer chose {choice_mapping_inverse[computer_choice_number]}")

    # deciding the result of the match
    result = result_mapping(user_choice_number,computer_choice_number)
     
    
    # displaying result for each match
    if(result == 0):
        print("Draw match")
    elif(result == 1):
        print(f"You win!")
        no_of_wins +=1
    else:
        print("Computer wins!")
        no_of_losses +=1
    total_matches +=1

# x---------------------------------------------------------------------------------------------------------x

# Displaying final user score-card
print(f"Scorecard of {name}")
print(f"Total number of matches: {total_matches}")
print(f"Number of matches won: {no_of_wins}")
print(f"Number of matches lost: {no_of_losses}")
print(f"Number of draw matches: {total_matches-(no_of_wins+no_of_losses)}")

# x---------------------------------------------------------------------------------------------------------x
