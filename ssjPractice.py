import os
import sys
from pynput import keyboard

# Clears terminal when called
def clearTerminal():
    os.system('cls' if os.name == 'nt' else 'clear')

# Takes the question as an argument, returns 1 if "y", returns 0 if "n", repeats if input isnt either. Takes user input as argument
def yesNo(prompt):
    while True:
        print(prompt)
        answer = input().strip().lower()

        if exitCheck(answer) == 1: continue       

        if answer == "y":
            return 1

        elif answer == "n":
            return 0

        clearTerminal()
        print('Not a valid input, please only type a "y" or an "n"')

# Terminates the program if "exit" is typed at any point, checks if input is "exit" then terminated based on a y/n. Returns 1 if no. Takes user input as argument
def exitCheck(prompt):
    clearTerminal()
    if prompt.strip().lower() != "exit":    return

    if yesNo("Are you sure you want to exit? (y/n)") == 1:
        print("Terminating program...")
        sys.exit(0)

    print("Not terminating, returning...")
    return 1

# Prints commands to terminal if "help" is typed at any point, checks if input is "exit"
def helpCheck(prompt):
    clearTerminal()
    if prompt.strip().lower() != "help":    return
    
    print("COMMAND LIST:")
    print("exit | terminates the program if typed")

def on_press(key):
    try:
        print('alphanumeric key {0} pressed'.format(key.char))
    except AttributeError:
        print('special key {0} pressed'.format(key))

def on_release(key):
    print('{0} released'.format(key))
    if key == keyboard.Key.esc:
        # Stop listener
        return False


# Handles game logic and display | awkward note: There is probably a better way to do this but idc T-T
def gameLoop():
    clearTerminal()
    gameOver = False

    while not gameOver:
        print()
        print()
        print("f")
        print("----------------------------------------|----------------------------------------")
        print("f")
        print()
        print("Begin holding your slide bind, or press esc to quit the game")

        gameOver = True



# * MAIN CODE START
# * MAIN CODE START
# * MAIN CODE START

print("Welcome to my ssj practice application :D")
print("This program is designed to help Ultrakill speedrunners get the timing down for ssjs.")
print("It will also tell you how early/late you were for the timing.")
print('Type "exit" to terminate the program at any time that accepts user input.')
print("Made by awkward :)")
print()

while True:
    print('Type "begin" to start the game or "help" for a list of commands!')

    answer = input().strip().lower()

    if exitCheck(answer) == 1: continue
    helpCheck(answer)

    if answer == "begin":
        gameLoop()


