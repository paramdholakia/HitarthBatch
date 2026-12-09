print("Welcome to Rock Paper Scissors")

p1Score = 0
p2Score = 0

while p1Score < 5 and p2Score < 5: # Game Loop
    print("1 = Rock")
    print("2 = Paper")
    print("3 = Scissors")

    p1Move = int(input("Enter Player 1 Move : "))
    p2Move = int(input("Enter Player 2 Move : "))

    if p1Move < 1 or p1Move > 3 or p2Move > 3 or p2Move < 1:
        continue


    # Game Logic
    if p1Move == 1: # Player 1 Chooses Rock
        if p2Move == 1:
            print("IT'S A TIE!")
        elif p2Move == 2:
            print("Player 2 Won!")
            p2Score += 1
        else:
            print("Player 1 Won!")
            p1Score += 1
    elif p1Move == 2: # Paper
        if p2Move == 2:
            print("IT'S A TIE!")
        elif p2Move == 3:
            print("Player 2 Won!")
            p2Score += 1
        else:
            print("Player 1 Won!")
            p1Score += 1
    else: # Scissors 
        if p2Move == 3:
            print("IT'S A TIE!")
        elif p2Move == 1:
            print("Player 2 Won!")
            p2Score += 1
        else:
            print("Player 1 Won!")
            p1Score += 1

    print("\n----------------------------------------------------")
    print("\n-------------------ScoreBoard-----------------------")
    print("Player 1 Score : ", p1Score)
    print("Player 2 Score : ", p2Score)
    print("\n----------------------------------------------------")
