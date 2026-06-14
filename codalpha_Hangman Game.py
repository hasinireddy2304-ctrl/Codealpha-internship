import random

words=["python","computer","hangman","programming","developer"]

word=random.choice(words)
guessed_letters=[]
attempts=6

display=["_"]*len(word)

print("Welcome to Hangman!")
print("Guess the word one letter at a time.")

while attempts>0 and "_" in display:
    print("\nWord:"," ".join(display))
    print("Attempts remaining:",attempts)
    guess=input("Enter a letter:").lower()

    if len(guess)!=1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue
    guessed_letters.append(guess)

    if guess in word:
        print("Correct!")
        for i in range(len(word)):
            if word[i]==guess:
                display[i]=guess
    else:
        print("Wrong guess!")
        attempts-=1

if "_" not in display:
    print("\nCongratulations! You guessed the word:",word)
else:
    print("\nGame Over! The word was:",word)