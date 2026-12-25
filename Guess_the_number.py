import random
Number_to_guess=random.randint(1,100)
while True:
    try:
        Guess=int(input("Guess a number between 1 and 100: "))
        if Guess<Number_to_guess:
            print("Too low! Try again.")    
        elif Guess>Number_to_guess:
            print("Too high! Try again.")
        else:
            print("Congratulations! You guessed the number.")
            break
    except ValueError:
        print("Invalid input. Please enter a valid integer.")    
