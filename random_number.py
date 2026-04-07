# import random 
# pin_code = int(input("Enter a 4-digit PIN code: \n"))
# if 1000 <= pin_code <= 9999:
#     random_number = random.randint(1000, 9999)
#     print(f"Your PIN code is: {pin_code}")
#     print(f"The random number generated is: {random_number}")
#     if pin_code == random_number:
#         print("Congratulations! Your PIN code matches the random number. You win!")
#     else:
#         print("Sorry, your PIN code does not matchthe random number. You lose.")
# else:    print("Invalid PIN code. Please enter a 4-digit number.")

#code to generate a random number between 1000 and 9999 including 1000 and 9999
# import random
# pin_code =random.randint(1000, 9999)
# user_input=int(input("Enter a 4-digit PIN code: \n"))
# if len(str(user_input)) != 4:
#     print(f"Please enter 4 digits")
# elif user_input == pin_code:  
#     print("Congratulations! Your PIN code matches the random number. You win!")
# else:
#     print("Sorry, your PIN code does not match the random number. You lose.")
#     print(f"The random number generated is: {pin_code}")    
#
# 
# code to generate a random number between 0 and 1 not including 1
# import random
# random_number = random.random()
# print(random_number)

# code to generate a random number between 0 and 5  not including 5
# import random
# random_number = random.random()*5
# print(random_number)

# #head or tail code using randint 
# import random 
# print("Welcome to the head or tail game!")
# input("Press Enter to start...")
# random_number = random.randint(0,1)
# if random_number == 0:
#     print("The result is: Head")        
# else:
#     print("The result is: Tail")
    

# #head or tail code using random.random()
# import random 
# print("Welcome to the head or tail game!")
# input("Press Enter to start...")
# random_number = random.random()
# if random_number >= 0.5:
#     print("The result is: Head")        
# else:
#     print("The result is: Tail")


