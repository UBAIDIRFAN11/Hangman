import random

print("H A N G M A N")

valid = False
playing = True
wins = 0
losses = 0

while playing:

    while valid != True:
        user_choice_input = input('Type "play" to play the game, "results" to show the scoreboard, and "exit" to quit: ')

        if user_choice_input in ("play", "results", "exit"):
            valid = True



    if user_choice_input == "play":
        #start game

        list_of_words = ["python", "java", "swift", "javascript"]

        random_word = random.choice(list_of_words)

        # random_word_hint = random_word[0:3:1]
        # hyphen_length = len(random_word)
        #
        #
        # hyphens = ""
        # for i in range(hyphen_length):
        #     hyphens += "-"

        # if user_input == random_word:
        #     print("You survived!")
        # else:
        #     print("You lost!")

        word = list("-" * len(random_word))
        lives = 8
        previously_guessed_letters = []
        while lives > 0:
            print("".join(word))
            user_letter_input = input("Input a letter: ")

            if len(user_letter_input) != 1:
                print("Please, input a single letter.")
                continue

            if not (user_letter_input.isalpha() and user_letter_input.islower()):
                print("Please, enter a lowercase letter from the English alphabet.")
                continue

            if user_letter_input in previously_guessed_letters:
                print("You've already guessed this letter.")
                continue

            if user_letter_input in word:
                print("No improvements.")
                lives -= 1
            elif user_letter_input not in random_word:
                print("That letter doesn't appear in the word.")
                lives -= 1
            else:
                previously_guessed_letters.append(user_letter_input)
                for j in range(len(random_word)):
                    if random_word[j] == user_letter_input:
                        word[j] = user_letter_input

            # no hashes in word means the list must be filled with
            # all letters from the random_word, so user wins, exit loop
            if "-" not in word:
                print("You guessed the word " + "".join(word) + "!")
                print("You survived!")
                wins +=1
                break
        if lives == 0:
            print("You lost!")
            losses +=1

        print("Thanks for playing!")
        valid = False

    elif user_choice_input == "results":
        print("You won: " + str(wins) + " times")
        print("You lost: " + str(losses) + " times")
        valid = False
    elif user_choice_input == "exit":
        playing = False