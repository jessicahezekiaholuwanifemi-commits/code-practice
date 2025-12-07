import random
def guess_number():
    number_to_guess = random.randint(1, 10) attempts = 5
    print("The Queen's Challenge: Guess the number in 5 attempts or less!")
    while attempts > 0:
