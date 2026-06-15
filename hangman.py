import random

# List of predefined words
words = ["python", "computer", "programming", "hangman", "developer"]

# Select a random word
word = random.choice(words)

guessed_letters = []
attempts_left = 6

print("🎮 Welcome to Hangman!")
print("Guess the word one letter at a time.")

while attempts_left > 0:
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct guess!")
    else:
        attempts_left -= 1
        print("❌ Wrong guess!")
        print("Attempts left:", attempts_left)

if attempts_left == 0:
    print("\n💀 Game Over!")
    print("The word was:", word)
