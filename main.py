import random

words = ("apple", "orange", "banana", "coconut", "pineapple")
randword = random.choice(words)

hangman_art = {
    0 : ("   ",
         "   ",
         "   "),
    1 : (" O ",
         "   ",
         "   "),
    2 : (" O ",
         " | ",
         "   "),
    3 : (" O ",
         "/| ",
         "   "),
    4 : (" O ",
         "/|]",
         "   "),
    5 : (" O ",
         "/|] ",
         "/  "),
    6 : (" O ",
         "/|]",
         "/ ]")
}

word_guess = ""
current_stage = 0
letters_guessed = ""
for letter in randword:
    word_guess+= "_"


while word_guess != randword and current_stage<7:
    hangman = hangman_art.get(current_stage)

    for line in hangman:
        print(line)
    print(word_guess)
    current_guess = input("Guess a letter: ")
    if current_guess == randword:
        print("YOU WIN")
        break
    elif len(current_guess) == 1:
        letters_guessed += current_guess
        char_index = randword.find(current_guess)
        if char_index != -1:
            print("You got A letter!")
            word_guess =  word_guess[:char_index] + current_guess + word_guess[char_index+1:]
        else:
            print(f"{current_guess} is not in the word.")
            current_stage +=1
    else:
        print(f"{current_guess} is invalid")
print(f"The word was {randword}, you lose!")