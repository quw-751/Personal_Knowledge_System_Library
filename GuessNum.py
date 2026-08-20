import random
import math

def guess_number(range_max=10):
   set_number = random.choice(range(1, range_max + 1))
   user_guess = int(input("Guess the number: "))
   n = 0
   while user_guess != set_number and n < 5:
      n +=1
      if user_guess >= set_number:
         print("Too high.The number is between 1 and", user_guess)
         print("You have tried", n, "times.")
         print("Try again.")
      elif user_guess <= set_number:
         print("Too low.The number is between", user_guess, "and", range_max)
         print("You have tried", n, "times.")
         print("Try again.")
      elif user_guess == set_number:
         print("Congratulations! You guessed the number correctly.")
         print("You have tried", n, "times.")
         break
      
guess_number()