# 
# A program to append colours to a list based on user input
# 
# first_choice = input("Add the first colour you like: ")
# colour_list = []
# colour_list.append(first_choice)

# option = input("Do you want to add more colours? yes or no")
# if option.lower() == "yes":
#     selected_colour = input("Add the second colour you like: ")
#     colour_list.append(selected_colour)

#     print(f"The colours you like are: {colour_list}")
    
# elif option.lower() == "no":
    
#     print(f"The colour you like is: {first_choice}")
# else:
#     print("Invalid option, please type yes or no")

# A program to extend a list of students in class A with students in class B    
# class_a = ["Ahmed", "Ali", "Sara", "Mona"]
# class_b = ["Omar", "Yousef", "Huda", "Laila"]
# all_studets = []
# all_studets.extend(class_b)
# all_studets.extend(class_a)
# print(all_studets)

# #another way to extend a list of students in class A with students in class B
# students = class_b + class_a
# print(students) 
# print(type(students))

# name = input("Enter your name")
# if name:
#     print(f"Hello {name}")  
# else:    print("You did not enter your name")


# numbers = [1, 2, 3, 4, 5]
# user_guess= int(input("Enter a number between 1 and 5: \n"))
# if user_guess in numbers:
#     print(f"Congratulations! You guessed a number in the list: {user_guess}")   
# else:    print(f"Sorry, {user_guess} is not in the list of numbers: {numbers}") 

#setting up a list for current books
current_books_list = []
#adding books to the list based on user input
owned_book= input("Enter the name of a book you own: ")
#adding user input books to the current books list
current_books_list.append(owned_book)
#asking user if they want to add another book and adding it to the list if they do
another_book = input("Enter the name of another book you own: ")
#checking if the user entered another book and adding it to the list if they did, otherwise printing the current books list
if another_book:
    current_books_list.append(another_book)
    print(f"Your Library: {current_books_list}")
# if the user did not enter another book, print the current books list
else:    print(f"Your Library: {current_books_list}")
# setting up a list for wishlist books and adding books to the list based on user input
Wishlist_books = []
wish_book1 = input("Enter the name of a book you wish to have: ")
Wishlist_books.append(wish_book1)
wish_book2 = input("Enter the name of another book you wish to have: ")
#checking if the user entered another book and adding it to the wishlist if they did, otherwise printing the current wishlist
if wish_book2:
    Wishlist_books.append(wish_book2)
    print(f"Your Wishlist: {Wishlist_books}")
# if the user did not enter another book, print the current wishlist
else:    print(f"Your wishlist: {Wishlist_books}")
# printing the current library and wishlist before donation
print (f"Your Library: {current_books_list}")
print (f"Your Wishlist: {Wishlist_books}")

# asking the user to enter a book from their library they wish to donate and checking if the book is in their library, if it is, remove it from the library and print the final library after donation, otherwise print a message saying that the book cannot be donated because it is not in the library
donated_book = input("Enter a book from your library you wish to donate: ")
# checking if the donated book is in the current books list, if it is, remove it from the list and print the final library after donation, otherwise print a message saying that the book cannot be donated because it is not in the library    
if donated_book in current_books_list:
    current_books_list.remove(donated_book)
    print(f"final library after dnation: {current_books_list}")
# if the donated book is not in the current books list, print a message saying that the book cannot be donated because it is not in the library
else:    print(f"Sorry, you cannot donate {donated_book} because it is not in your library: {current_books_list}")
