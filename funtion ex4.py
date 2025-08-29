#computer pick random number
#user picks a number
#compare user and computer number
#tell user higher or lower than computer number
#user needs to pick number until user number == computer number
#loop?
#print result?


#1computer pick number
#while user guess is not == to computer guess
#2user makes guess
#3compare computer and user number
#4if too low guess again
#5if to high guess again
#6if user and computer number == win
#7end while loop
#end program
import mylib
from mylib import get_int
import random
computer_guess = random.randint(1,10)


user_guess = computer_guess - 1
while user_guess != computer_guess:
    user_guess = mylib.get_int("make a guess: ")
    if user_guess < computer_guess:
        print("guess is too small, try again.")
    if user_guess > computer_guess:
        print("guess is too big, try again.")
    if user_guess == computer_guess:
        print("you guessed it!")





