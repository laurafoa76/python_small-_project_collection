import math
#comparing numbers 
#n, m = 2, 2
#if n>m:
#    print(f"{n} is greater than {m}")
#elif n<m:
#    print(f"{n} is less than {m}")
#else:    print(f"{n} is equal to {m}")

#Using if condition to compare numbers and assign new values
#n, m = 2, 2
#if ((n > 2 and n != m) or (n == m)):
#   n =n + 1
#    m = m + 2
#print(f"the value of n = {n}, the value of m =  {m}")

#while loop
#n = 0
#while n < 10:
#    n = n + 1
#print(n)

#for loop
#for i in range(10):    
#    print(i)

#for i in range(1, 11):
#    print(i)

#for i in range(5, 1, -1):
#    print(i)
#print(int(5/2))
#print (math.floor(9/2))
#print(math.ceil(9/2))
#print(math.floor(5/2))
#print(math.pow(5,2))

# arrays in python 
my_array = [1, 2, 3, 4, 5]
#print(my_array [1:3]) # prints the numbers in location 1 array not including 3
#print(my_array[0]) # prints the first element of the array
#my_array.append(6) # adds 6 to the end of the array
#print(my_array) # prints the updated array
#my_array.pop(0)
#print(my_array) # prints the updated array after removing the element at index 3
#my_array.insert(2, 6) # inserts 6 at index 2
#print(my_array) # prints the updated array after inserting 6 at index 2
#n= 5
#arry= [0] * n # creates an array of size n filled with 0s
#print(arry) # prints the array
#print(len(arry)) # prints the length of the array
#a, b, c =[1, 2, 3] # assigns the values of the array to a, b, and c
#print(a, b, c) # prints the value of a    

#using index to print items in list
#for i in range(len(my_array)):
 #   print(my_array[i]) # prints each element of the array using a for loop  
#without using index to print items in list
#for n in my_array:
 #   print(n) # prints each element of the array using a for-each loop   
#with index and value
#for i, n in enumerate(my_array):
 #   print(i, n) # prints the index and value of each element in the array using enumerate  
num1= [1, 2, 3]
#num2=[4, 5, 6]
#using zip to combine two lists
#for n1, n2 in zip(num1, num2):
# print(n1, n2)
#my_array.reverse()
#print(my_array)
#my_array.sort()
#my_array.sort(reverse=True)
#print(my_array)
#arr = [i+i for i in range(10)] # creates a list of even numbers from 0 to using list comprehension
#print(arr) # prints the list of even numbers
s = "hello world"
#for c in s:
 #  print(c) # prints each character in the string using a for loop    
#print(s[0:2]) # prints the first two characters of the string
#strings = ["hello", "world", "python"]
#print("".join(strings)) # joins the list of strings into a single string without any separator
#print(" ".join(strings)) # joins the list of strings into a single string with a space
#mymap = {"a": 1, "b": 2, "c": 3}
#for key in mymap:  
 #print(key) # prints the keys of the dictionary
#for value in mymap.values():
 #print(value) # prints the values of the dictionary
#for key, value in mymap.items():
 #print(key, value) # prints the keys and values of the dictionary       

#def add(a, b):
 #   return ((a + b)/5)
#print(add(10, 5))
#def outer(x):
 #   def inner(y):
  #      return x + y
   # return inner    
#print(outer(x)(y)) # prints 15 by calling the outer function with 5 and then calling the inner function with 10

#input and output
#name= input("what is ypur name? ")
#date_birth= input("what is your date of birth? ") # takes user input and converts it to lowercase    
#age = 2026 - int(date_birth) 
#print(f"Hello {name} your age is {age}")


#weight = int(input("what is your weight? "))
#unit = input("what unit do you want to convert to? (lb or Kg) ")
#if unit.upper() == "Kg":
 #   converted_weight = weight / 0.45
  #  print("weigth in Ib: " + str(converted_weight))
#else:    
 #   converted_weight = weight * 0.45
  #  print("weight in Kg: " + str(converted_weight))


#class Students:
 #   def __int__(self, name, year, teacher):
  #      self.name= name 
   #     self.year = year
    #    self.teacher = teacher 


   # def display_info(self):
      #  print(self.name)

#first = Students("John", 2020, "Mr. Smith")

#first.display_info()

#student1 = Students("John", 2020, "Mr. Smith")
#print(student1)    
class Invoice:
    def __init__(self, username, amount, due_date):
        self.username = username
        self.amount = amount
        self.due_date = due_date    

    def display_invoice(self):
         print(f"Hello {self.username}:")
         print(f"the Amount due is: ${self.amount:.2f} ")
         print(f"Due date: {self.due_date}")  
         
         
bill1 = Invoice("John", 100, "2023-12-31")
bill2 = Invoice("Jane", 150, "2023-11-30")
                
bill1.display_invoice()
bill2.display_invoice()





