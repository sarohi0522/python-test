Secret = 3
i = 0
while i < 5:
    UserGuess = int(input("Enter your guess (between 1 and 5):"))
    
    if UserGuess == Secret:
        print(" Good job! You guessed the secret number!")
        
    elif UserGuess < Secret:
        print(" your guess is too low. Try going a little higher.")
    else:
        print("Your guess is too high. Try going a little lower.")
        i += 1
    



