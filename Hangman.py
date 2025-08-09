import random

word_list = ['apple', 'bread', 'chair', 'dream', 'eagle']

secret_word = random.choice(word_list)
guessed_letters = []
incorrect_guesses = 0
max_guesses = 6
display_word = ['_' for _ in secret_word]

print("Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print("You have 6 incorrect guesses allowed.")

while incorrect_guesses < max_guesses and '_' in display_word:
    print("\nWord:", ' '.join(display_word))
    print(f"Incorrect guesses left: {max_guesses - incorrect_guesses}")
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter a single alphabetic character.")
        continue

    if guess in guessed_letters:
        print("🔁 You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Good guess!")
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display_word[i] = guess
    else:
        print("Wrong guess.")
        incorrect_guesses += 1

print("\n🔚 Game Over!")
if '_' not in display_word:
    print("Congratulations! You guessed the word:", secret_word)
else:
    print("You ran out of guesses. The word was:", secret_word)
