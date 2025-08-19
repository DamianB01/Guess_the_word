import random

def choose_word(word_list):
    return random.choice(word_list)

def check_letter(word, letter):
    return letter in word

def play_game():
    while True:
        random_word = choose_word(words)
        i = 0
        while i < 5:
            letter = input("Enter the letter: ").strip().lower()
            if len(letter) != 1 or not letter.isalpha():
                print("Enter single letter!")
                continue
            if check_letter(random_word, letter):
                print("Yes")
            else:
                print("No")
            i += 1
        ans = input("What is an answer? ").strip().lower()
        if ans == random_word:
            print(f"Yes! You won! {random_word.capitalize()} is a correct answer")
        else:
            print(f"You lost! {random_word.capitalize()} is a correct answer")
        more = input("Press 1 if you wanna play again ").strip()
        try:
            more = int(more)
        except ValueError:
            more = 0
        if more != 1:
            break

words = ["important", "community", "beautiful", "remember", "challenge",
         "technology", "understanding", "information", "enthusiasm", "opportunity",
         "construction", "transportation"]

play_game()

