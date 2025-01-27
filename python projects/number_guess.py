import random
number_to_guess= random.randint(1,100)
while True:
    try: 
        guess=int(input("Guuess the number between 1 and 100:"))
    
        if guess<number_to_guess:
             print("lower number, plz insert higher value to guess it correctly!")
        elif guess>number_to_guess:
            print("Higher number, plz enter lower value to guess it correctly! ")
        elif guess==number_to_guess:
            print("yuppie! u guessed it correctly!")
            break
        else:    
            print("invalid input")        
    except ValueError:
        print("Please enter  valid number")


