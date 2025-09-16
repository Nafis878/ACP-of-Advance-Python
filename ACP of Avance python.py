import random

lower_bound = 1
upper_bound = 10
max_attempts = 12
secret_number = random.randint(lower_bound, upper_bound)






def get_guess():
    while True:
        guess = int(input("Guess a number between 1 and 10: "))
        if lower_bound <= guess <= upper_bound:
            return guess
        else:
            print("Invalid input. Please enter a number within the specified range.")




def check_guess(guess, secret_number):
    if guess == secret_number:
      return "Correct"
    elif guess < secret_number:
        return "Too low"
    else:
        return "Too high"



def play_game():
    attempts = 0
    won = False

    while attempts < max_attempts:
        attempts += 1
        guess = get_guess()
        result = check_guess(guess, secret_number)
        if result == "Correct":
            print(f"Congratulations! You guessed the secret number {secret_number} in {attempts} attempts.")
            won = True
            break
        else:
            print(f"{result}. Try again!")
    if not won:
        print(f"Sorry, you ran out of attempts! The secret number is {secret_number}.")



if __name__ == "__main__":
    print("Welcome to the Number Guessing Game!")
    play_game()


# Define a tuple
GFG_tuple = (1, 2, 3)

# Convert the tuple to a list
GFG_list = list(GFG_tuple)
print(GFG_list)

import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen settings
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Simple Robot Simulation')

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Robot settings
robot_pos = [400, 300]
robot_size = 50
robot_speed = 5

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        robot_pos[0] -= robot_speed
    if keys[pygame.K_RIGHT]:
        robot_pos[0] += robot_speed
    if keys[pygame.K_UP]:
        robot_pos[1] -= robot_speed
    if keys[pygame.K_DOWN]:
        robot_pos[1] += robot_speed

    # Clear screen
    screen.fill(WHITE)

    # Draw robot (a simple rectangle)
    pygame.draw.rect(screen, RED, (*robot_pos, robot_size, robot_size))

    # Update display
    pygame.display.flip()

    # Cap the frame rate
    pygame.time.Clock().tick(30)


class Addition:
    # Defininf a constructor
    def __init__(self,x,y,z):
        # with the help of self.xyz 
		# we are initializing instance variable
        self.num1=x
        self.num2=y
        self.num3=z

    def result(self):
        self.num=self.num1+self.num2+self.num3
        print('Output:',self.num)


# Here we create the object for call 
# which calls the constructor
x = int(input("Enter 1st Number"))
y = int(input("Enter 2nd Number"))
z = int(input("Enter 3rd Number"))
Sum = Addition(x,y,z)

# calling the instance method 
# using the object Sum
Sum.result()
