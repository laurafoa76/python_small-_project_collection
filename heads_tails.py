
# Creating heads and tails tosing game using random.random() and random.randint(0, 1) modules
#importing random module to generate random numbers
import random 
#Printing some instructions for the user to choose a method to toss the coin
print("""Welcome to the Coin Guessing game!
      Choose a method to toss the coin:
      1. Using random.random()
      2. Using random.randint()""")
#Taking the user's choice for the method to toss the coin. Then the computer will generate a random number based on the user's choice and determine the result of the coin toss (heads or tails) accordingly.
# Finally, the user will be prompted to guess the result of the coin toss, and the program will compare the user's guess with the computer's result to determine if the user won or lost. The computer's result will also be displayed at the end of the game.  
choice = input("Enter your choice (1 or 2): ")
if choice == "1":
    random_number = random.random()
    if random_number >= 0.5:
        computer_result ="Heads"
    else:
        computer_result="Tails"
elif choice =="2":
    if random.randint(0,1) == 0:
        computer_result ="Heads"
    else:
        computer_result="Tails"
else:
    print("Invalid choice. plesae select either 1 or 2")
    
#Taking the user's guess for heads or tails
user_choice = input("Enter your Guess (Heads or Tails): ")
if user_choice.lower() == computer_result.lower():
    print("Conguratulations! You won!")
else:
    print("Sorry, you lost!")
    
print(f"The computer's coin toss result was : {computer_result}")