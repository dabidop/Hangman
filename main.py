import random

word_list = ["aardvark", "baboon", "camel", "house", "dog", "cat", "ball", "tree", "computer", "lighter"]

print("----------WELCOME TO HANGMAN----------")
chosen_word = random.choice(word_list)
word_empty = ["_"] * len(chosen_word)
lives = 7

print(f"The word has {len(chosen_word)} letters.")

while lives > 0:
    print(f"You have {lives} lives left.")
    letter = input("Choose a letter: ").lower()
    if letter in chosen_word:
        for i, char in enumerate(chosen_word):
            if char == letter:
                word_empty[i] = letter
        print("Correct!")
        print(f"Your progress is {word_empty}")
    else:
        lives -= 1
        print("Incorrect! You lose a live")
    if "_" not in word_empty:
        print("You win!")
        break

if lives == 0:
    print(f"You lose! The word was: {chosen_word}")