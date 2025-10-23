#comments in python start with the # symbol
# The purpose of making comments is to explain 
# the code and make it more understandable for humans
# Comments are ignored by the python interpretator 
# they are notes for anyone reading the code
# variables are used to store values
name= "alayna" #this is a string variable
#string variables are used to store text data
#notes by the quotation marks around the text
age= 15       # this is an integer variable
# integer variables are used to store whole numbers
height= 5,7       # this is a float variable
# float variables are used to store decimal numbers
is_student = True # this is a boolean variable 
# boolean variables are used to store True or False values
print("name", name)
print("age", age)
print("height", height)
print("is student", is_student)
# when we make sentences with python
# we can use the + symbol to join things together
print("hello, my name is "+name+". I am " +str(age)+ "years old." +  "my height is" + str(height))
#Notes: we used the str() function to convert the integer 'age' to a string 
#so that we can concatenate it with other strings
print("i am" + str(height) + "feet tall")
# this is the old or classic way of formatting strings in python
# there are newer methods like f-strings and the ()formant method
print(f"my name is {name}, I am {age} years old and {height} feet tall.")
#challenge: create 5 more strings using f-strings
date="2024-06-15"
weather="sunny"
mood="neutral"
hobby="reading"
city="chicago"
print(f"today is {date} and it is a {weather} day. I feel {mood}, and my favorite hobby is {hobby} . We are in {city}")
print("we did it!")
print("we did something else")
