# class User:
#     def __init__(self, first_name, last_name, email, password, status="inactive"):
#         self.first_name = first_name
#         self.last_name = last_name 
#         self.email = email
#         self.password = password 
#         self.status = status


# def craete_user():
#     first_name = input("Enter your first name: ")
#     last_name = input("Enter your last name: ")
#     email = input("Enter your email: ")
#     password = input("Enter your password: ")
#     return User(first_name, last_name, email, password)

# user1 = craete_user()
# print(user1.first_name)


    

#print("Welcome to the Youtube Channel Name Generator: ")
#name = input("What is your nickname?\n")
#channel_topic = input("What is your channel about?\n")
#print(channel_topic)
#print("You could name your channel "  +   channel_topic  +  ' with '  + name )
#print("cooking" [1:4])

#calculating the area of a room and the cost of painting it 
#length = input("Please enter Length of room: \n")
#width = input("Please enter Width of room: \n")
#cost_per_square_meter = input("Please enter Cost per square meter: \n")
#print("The total area of the room is: " + str(int(length) * int(width)))

#print("Give the guy: £" + str(int(length) * int(width) * int(cost_per_square_meter)))

#calculating the time of a course in hours and minutes
# total_minutes = input("Please enter the total minutes of the course: \n")
# hours = int(total_minutes) // 60
# minutes = int(total_minutes) % 60
# seconds = int(total_minutes) * 60
# print(f"The course is {hours} hours and {minutes} minutes and {seconds} seconds long.")

#calculating the time of a course in hours and minutes and seconds
total_seconds = int(input("Please enter the total seconds of the course: \n"))
hours = total_seconds // 3600
minutes = (total_seconds % 3600) // 60
seconds = (total_seconds) % 60
print(f"The course is {hours} hours and {minutes} minutes and {seconds} seconds long.")


#age = input("How old are you? \n")
#print(f" You were born in {2026 - int(age)}")