import random

# Word list
words = ["apple", "tiger", "chair", "robot", "plant"]

# Choose random word
word = random.choice(words)

# Initialize guessed word
guessed = ["_"] * len(word)

# Reveal 2 random letters as hint
hint_indices = random.sample(range(len(word)), 2)

for i in hint_indices:
    guessed[i] = word[i]

# Attempts
attempts = 6

# Store guessed letters
guessed_letters = []

print("🎮 Welcome to Hangman Game!")
print("💡 Hint: 2 letters are already revealed!")

# Game loop
while attempts > 0 and "_" in guessed:
    print("\nWord:", " ".join(guessed))
    print("Guessed letters:", guessed_letters)

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("⚠️ Already guessed!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct guess!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        attempts -= 1
        print("❌ Wrong guess! Attempts left:", attempts)

# Result
if "_" not in guessed:
    print("\n🎉 You WON! The word was:", word)
else:
    print("\n💀 You LOST! The word was:", word)
