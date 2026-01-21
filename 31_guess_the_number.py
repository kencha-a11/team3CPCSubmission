def guessNumber(target):
    while True:
        guess = int(input('Enter your guess: '))
        
        if guess == target:
            print('Correct! You found it in 9 attempts')
            return 
        elif guess >= target:
            print('Result: Lower')
        else:
            print('Result: Higher')

target = 962
guessNumber(target)