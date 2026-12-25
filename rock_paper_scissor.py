import random

ROCK="r"
SCISSOR="s"
PAPER="p"
emojis={"r":"🗻","p":"📃","s":"✂"}
choices= tuple(emojis.keys())

def get_user_choice():
  while True:
    user_choice=input("Rock,Paper,Scissor? (r/p/s) : ").lower()
    if user_choice in  choices:
         return user_choice
    else:
        print("Invalid")

def display_choices(user_choice,computer_choice):
    print(f"you chose{emojis[user_choice]}") 
    print(f"computer chose{emojis[computer_choice]}") 
   
def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        print("Tie")

    elif (
        (user_choice == ROCK and computer_choice == SCISSOR) or
        (user_choice == SCISSOR and computer_choice == PAPER) or
        (user_choice == PAPER and computer_choice == ROCK)
    ):
        print("You won the game! 🥳")

    else:
        print("You lost the game 😔")
def play_game():     
 while True:
    user_choice = get_user_choice()   
    computer_choice=random.choice(choices)
      
    display_choices(user_choice,computer_choice)
    determine_winner(user_choice,computer_choice)    
        
    should_continue=input("continue ? (yes/no) : ").lower()  
    if should_continue=="no":
        print("Thank You for playing : ")
        break


play_game()
