#comments in Python start with the '#'
# The purpose of comments is to explain
# The code and make it more undertsandable
# Comments are ignored by the Python therpreter
# They are notes for anyone reading the code

# variables are used to store sata values
name = "Fatima" # This is a string variable
 # string variables are used to store text data
# noted by the qutation marks around the test.
age = 15 # This is an intiger variable
# Intiger variables are used to store whole numbers
height = 5 # Thiw iw q float variable
#float variab;es are used to store decimal variables
is_student= True #This os a boolean variable
# Now we will print the variables in the console
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is Student:", is_student)

# When we make sentences in python
# We can use the + sybol to join string together.
# Conceatration is the process of joing strings using the + operater.
print("Hello, my name is " + name + " .I am " + str(age) + " years old.")
# Note: We use the str() function to convert the intiger 'age' to a string
 # so that we can communicate it with the other strings.
print("I am "+ str(height) + " feet tall ")
# This is the old or classic way of formatting strings in python.
# There are newer methods like f-stings and the format () method
print(f"My name is {name}, I am {age} years old and {height} feet tall.")
#challeng: create 5 or more strings using f-strings
date = "2025-21-10"
weather = "chilly"
mood = "happy"
hobby = "volleyball"
city = "Chicago"
# Sprint a sentaence using all the variables above using f-strings
print(f"Today is {date}, and the weather today is {weather}. Right now I am {mood} especially when I play {hobby} in {city}."), 