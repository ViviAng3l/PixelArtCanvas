#project

#name: Vivian Lo
#due date: November 23, 2025

import os

# takes the width and height input from the user and returns it as rows and coloumns
def get_row_coloumn(user_input):
    
    try:
        
        pairs = user_input.split(',') #retrieve the numbers itself by using the string method 'split'
        
        # if there are more than two numbers submitted by the user it is invalid
        if len(pairs) != 2:
            print("Please enter two numbers seperated by a comma (ex. 6, 7)")
            return None
        
        # first number in pairs represents the rows, the second represents the coloumn
        r = int(pairs[0]) # access each number individually by index
        c = int(pairs[1])
        
        if r > 50 or c > 50:
            print("Maximum canvas is 50 by 50.")
            return None
        
        # user cannot input negative rows or coloumns
        elif r <= 0 or c <= 0:
            print("Please enter positive numbers greater than zero.")
            return None
        
        return r, c
    
    # any input from the user that are not integers are considered invalid
    except ValueError:
        print("Please enter numbers.")
        return None

# function that takes the row and coloumn and produces a canvas
def create_canvas(get_pair):
    
    r = get_pair[0] # row is represented by the first numnber in the pair
    c = get_pair[1] # coloumn is represented by the second numnber in the pair
    
    grid = []
    
    for i in range(r): # create amount of rows according to input of height
        rows = []
        
        for j in range(c): # for each row, it has 
            rows.append("⬜️") # this emoji represents a blank canvas
        grid.append(rows)
        
    return grid

# function that takes user input and places pixel block in desired spot
def place_pixel(get_pixel, canvas):
    
    try:
    
        pairs = get_pixel.split(',')
        
        if len(pairs) != 2:
            print("Please enter two numbers seperated by a comma (ex. 6, 7)")
            return canvas
        
        r = int(pairs[0])
        c = int(pairs[1])
        
        # inputs are invalid if the row or coloumn is greater than the grid size, or if the inputs are negative
        if r >= len(canvas) or c >= len(canvas[0]) or r < 0 or c < 0:
            print("Out of bounds!")
            return canvas
            
        # this variable asks user for what colour
        choose_colour = colour_picker(input("Colour: "))
        canvas[r][c] = choose_colour # the coordinates that the user chose to colour is then set to that colour
    
    except ValueError:
        print("Please enter numbers.")
    
    return canvas
    
# function that returns coloured emoji according to user input
def colour_picker(choose_colour):
    
    # disctionary of colours
    palette = {"red":'🟥', 
               "orange":'🧡',
               "yellow":'💛',
               "green":'💚',
               "blue":'🩵',
               "purple":'💜',
               "pink":'🩷',
               "black":'🖤',
               "grey":'🩶',
               "white":'🤍',
               "brown": '🤎',
               "erase": '⬜️'}
    
    # if the user tries to enter a colour that is not offered, the specfiic coordinate will stay blank
    if choose_colour.lower() not in palette:
        print("Colour not in palette.")
        return "⬜️"
            
    return palette.get(choose_colour.lower())
    
# this function controls all the variables and functions 
def main():
    
    dimensions = None
    
    # while loop will keep looping if they continue to enter invalid input, otherwise, continue
    while dimensions is None:
    
        # variable that asks the user for grid size
        get_pair = input("Enter the height, width of canvas as pairs (ex. 6, 4 is 6 by 4): ")
        
        # variable that stores the grid size, as a pair of integers
        dimensions = get_row_coloumn(get_pair)
    
    # this variable calls a function that creates the blank canvas 
    canvas = create_canvas(dimensions)
    
    print("\nInitial Canvas:")
    for row in canvas:
        print("".join(row)) # this for loop takes the list and combines all the elements into strings

    while True:
        
        # this variable asks for a specific coordinate on the grid to colour
        get_pixel = input("Input pixel location (row, coloumn): ").lower()
        
        # 'q' to quit
        if get_pixel == 'q':
            break
        
        # canvas will update now from the get_pixel variable
        canvas = place_pixel(get_pixel, canvas)
        
        for row in canvas:
            print("".join(row))
  
# this function reads from a text file for the instructions on how this code works
def read_instruct():
        
    # opens the file
    file = open("cps 109 project _ description.txt")
    
    # reads lines from the file
    text = file.readlines()
    
    while True:
        
        # print all the lines our from the file
        for lines in text:
            print(lines.strip()) # strip() makes sure there is no whitespace characters
            
            
        go_back = input("Enter 'back' for the main menu: ").lower()
        if go_back == "back":
            file.close() # close file once user is done reading it
            os.system("clear")
            menu()
        else:
            os.system("clear")
            continue
            
# this function holds the interactive menu    
def menu():
    
    print("Welcome to the Pixel Art Creator!")
    print()
    print("a. Create pixel art")
    print("b. How it works")
    
    user = input("Selection: ").lower()
    if user == 'a':
        os.system('clear')
        main()
    elif user == 'b':
        os.system('clear')
        read_instruct()
    else:
        menu()
           

menu()
