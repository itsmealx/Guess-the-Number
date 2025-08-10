import random
import os
from art import logo

EASY = 12
MEDIUM = 8
HARD = 5


def clrscr():
    os.system("cls" if os.name == "nt" else "clear")


def set_difficulty():
    level = ["EASY", "MEDIUM", "HARD"]
    while True:
        user_guess = input(f"Select difficulty. {level}: ").strip().upper()
        if user_guess == "EASY":
            return EASY
        elif user_guess == "MEDIUM":
            return MEDIUM
        elif user_guess == "HARD":
            return HARD
        else:
            print(f"Enter a valid difficulty. {level}")


def check_answer(num: int, answer: int, attempts: int):
    if num > answer:
        print("Too high.")
        return attempts - 1
    elif num < answer:
        print("Too low.")
        return attempts - 1
    else:
        print(f"Congrats. You've guess the correct number: {answer}")


def play_guess_the_number():
    print(logo)
    print("I am thinking of a number between 1-100")
    number_to_guess = random.randint(1, 100)

    user_guess = 0
    attempts = set_difficulty()

    clrscr()
    while user_guess != number_to_guess:
        print(f"You have {attempts} attempts remaining.")
        while True:
            try:
                user_guess = int(input("Enter your guess: "))
            except ValueError:
                print("Only numbers are allowed.")
            else:
                clrscr()
                break

        attempts = check_answer(user_guess, number_to_guess, attempts)
        if attempts == 0:
            print(f"You've ran out of attempt. The correct answer was {number_to_guess}")
            return
        else:
            continue

play_guess_the_number()