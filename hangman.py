import random
stages = [
    # Stage 0: empty rod (no wrong guesses yet)
    r"""
   +---+
   |   |
       |
       |
       |
       |
 =========
""",
    # Stage 1: head
    r"""
   +---+
   |   |
   O   |
       |
       |
       |
 =========
""",
    # Stage 2: body
    r"""
   +---+
   |   |
   O   |
   |   |
       |
       |
 =========
""",
    # Stage 3: left arm
    r"""
   +---+
   |   |
   O   |
  /|   |
       |
       |
 =========
""",
    # Stage 4: right arm
    r"""
   +---+
   |   |
   O   |
  /|\  |
       |
       |
 =========
""",
    # Stage 5: left leg
    r"""
   +---+
   |   |
   O   |
  /|\  |
  /    |
       |
 =========
""",
    # Stage 6: right leg (person fully hanging = game over)
    r"""
   +---+
   |   |
   O   |
  /|\  |
  / \  |
       |
 =========
""",
]

#list of words.
# Rules for every word: lowercase, letters only, no spaces.
categories = {
    "names": [
        "ali", "ahmed", "sara", "fatima", "ayesha", "hassan", "hussain",
        "bilal", "zainab", "omar", "usman", "hamza", "maryam", "khadija",
        "imran", "kamran", "asad", "saad", "noman", "faisal", "nadia",
        "sana", "hina", "laiba", "iqra", "areeba", "mahnoor", "rabia",
        "amna", "sadia", "farhan", "zubair", "talha", "daniyal", "rida",
        "anam", "mehwish", "kashif", "junaid","diana", "ben", "john", "david", "emma", "sophia", "lucas",
        "oliver", "james", "emily", "daniel", "michael", "jessica",
        "anna", "chris", "liam", "noah", "olivia", "mia", "jack",
        "alice", "henry", "grace", "peter", "lily","zara","nick","abdulrehman",
    ],
    "countries": [
        "pakistan", "india", "china", "japan", "russia", "turkey", "egypt",
        "brazil", "canada", "mexico", "germany", "france", "italy", "spain",
        "portugal", "england", "ireland", "norway", "sweden", "finland",
        "denmark", "greece", "poland", "ukraine", "iran", "iraq", "qatar",
        "kuwait", "oman", "yemen", "jordan", "lebanon", "nepal", "bhutan",
        "thailand", "vietnam", "malaysia", "australia", "argentina",
        "morocco","new zealand","bangladesh","egypt","argentina",
    ],
    "animals": [
        "lion", "tiger", "elephant", "giraffe", "zebra", "monkey", "rabbit",
        "camel", "horse", "donkey", "goat", "sheep", "buffalo", "wolf",
        "fox", "bear", "deer", "leopard", "cheetah", "panda", "kangaroo",
        "dolphin", "whale", "shark", "octopus", "turtle", "crocodile",
        "snake", "eagle", "parrot", "peacock", "penguin", "owl", "sparrow",
        "crow", "squirrel", "hippo", "gorilla", "hamster",
    ],
    "coding": [
        "python", "program", "computer", "keyboard", "internet", "variable",
        "function", "database", "software", "hardware", "network", "browser",
        "monitor", "printer", "website", "internship", "developer",
        "algorithm", "language", "student", "university", "library",
        "terminal", "package", "project", "github", "coding", "laptop",
        "mouse", "screen", "loop", "string", "integer", "boolean", "module",
    ],
}

# Ask the player to choose a category (repeat until the choice is valid)
category = ""
while category not in categories:
    category = input("Choose a category (names / countries / animals / coding): ").lower().strip()
    if category not in categories:
        print("⚠️  Please choose one from the list.")

words = categories[category]   # the list of words for the chosen category
secret_word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_wrong = 6
BLANK = "-"     # symbol shown for a letter not guessed yet

print("=" * 35)
print("      WELCOME TO HANGMAN!")
print("=" * 35)
print(f"Category: {category}")
print(f"The word has {len(secret_word)} letters.")


# Game loop
while wrong_guesses < max_wrong:

    # Show the picture for the current number of wrong guesses
    # stages[0] = empty rod, stages[3] = head+body+arm, etc.
    print(stages[wrong_guesses])

    # Build the word: a correct letter takes the place of the dash
    # Example: secret word "python", guessed p and o  ->  P - - - O -
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display += letter.upper() + " "   # show the letter in its place
        else:
            display += BLANK + " "            # still hidden
    print("Word:", display)

    # Win check: no blanks left
    if BLANK not in display:
        print("\n🎉 You won! The word was:", secret_word)
        break

    print("Wrong guesses left:", max_wrong - wrong_guesses)
    if guessed_letters:
        print("Letters guessed:", ", ".join(guessed_letters))

    # Get the guess
    guess = input("\nGuess a letter: ").lower().strip()

    # Check the input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️  Please type exactly ONE letter.")
        continue
    if guess in guessed_letters:
        print("⚠️  You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Right or wrong?
    if guess in secret_word:
        count = secret_word.count(guess)   # how many times the letter appears
        print(f"✅ Correct! '{guess.upper()}' appears {count} time(s).")
    else:
        wrong_guesses += 1
        print("❌ Wrong!")


# Lose message (show the final full drawing too)
if wrong_guesses == max_wrong:
    print(stages[max_wrong])
    print("💀 Game over! The word was:", secret_word)