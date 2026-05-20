# Word list 
words = ["vetrivel"] 
# Random word selection 
word = random.choice(words) 
guessed_letters = [] 
wrong_attempts = 0 
max_attempts = 6 
# Hangman stages (6 attempts) 
stages = [ 
""" ----- 
|   
| 
         | 
         | 
         | 
         | 
    ========= 
    """, 
    """ 
     ----- 
     |   | 
     O   | 
         | 
         | 
         | 
    ========= 
    """, 
    """ 
     ----- 
     |   | 
     O   | 
     |   | 
         | 
         | 
    ========= 
    """, 
    """ 
     ----- 
     |   | 
     O   | 
    /|   | 
         | 
         | 
    ========= 
    """, 
    """ 
     ----- 
     |   | 
     O   | 
    /|\\  | 
         | 
         | 
    ========= 
    """, 
    """ 
     ----- 
     |   | 
     O   | 
    /|\\  | 
    /    | 
         | 
    ========= 
    """, 
    """ 
     ----- 
     |   | 
     O   | 
    /|\\  | 
    / \\  | 
         | 
    ========= 
    """ 
] 
 
print(" Welcome to Hangman!") 
print("Guess the word one letter at a time.\n") 
 
# Game loop 
while wrong_attempts < max_attempts: 
 
    # Display current stage 
    print(stages[wrong_attempts]) 
 
    # Show guessed word 
    display_word = "" 
    for letter in word: 
        if letter in guessed_letters: 
            display_word += letter + " " 
        else: 
            display_word += "_ " 
 
    print("Word:", display_word) 
 
    # Check win condition 
    if "_" not in display_word: 
        print("\n Congratulations! You guessed the word:", word) 
        break 
 
    # User input 
    guess = input("\nEnter a letter: ").lower() 
 
    # Validation 
    if len(guess) != 1 or not guess.isalpha(): 
        print("⚠ Please enter a single alphabet letter.\n") 
        continue 
 
    if guess in guessed_letters: 
        print("⚠ You already guessed that letter.\n") 
        continue 
 
    guessed_letters.append(guess) 
 
    # Check guess 
    if guess in word: 
        print(" Correct!\n") 
    else: 
        wrong_attempts += 1 
        print(" Wrong guess!\n") 
 
# Losing condition 
if wrong_attempts == max_attempts: 
    print(stages[wrong_attempts]) 
    print("💀 Game Over!") 
    print("The word was:", word)