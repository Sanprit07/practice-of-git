# calculator
# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
# choice=input()
# if choice == '+':
#     result = num1 + num2
#     print("Result:", result)

# elif choice == '-':
#     result = num1 - num2
#     print("Result:", result)

# elif choice == '*':
#     result = num1 * num2
#     print("Result:", result)

# elif choice == '/':
#     if num2 != 0:
#         result = num1 / num2
#         print("Result:", result)
#     else:
#         print("Error: Cannot divide by zero.")

# else:
#     print("Invalid input. Please select a valid operation.")







def game(a):
    print("Round: ",a)
    player_1 = input("Player 1 enter : ")
    player_2 = input("Player 2 enter : ")
 
    print("Round 1")
    if player_1 == "rock" and player_2 == "paper":
        print("Player 2 wins the round")

    elif player_1 == "rock" and player_2 == "scissor":
        print("Player 1 wins the round")

    elif player_1 == "rock" and player_2 == "rock":
        print("This round is a draw")

    elif player_1 == "paper" and player_2 == "scissor":
        print("Player 2 wins the round")

    elif player_1 == "paper" and player_2 == "rock":
        print("Player 1 wins the round")

    elif player_1 == "paper" and player_2 == "paper":
        print("This round is a draw")

    elif player_1 == "scissor" and player_2 == "scissor":
        print("This round is a draw")

    elif player_1 == "scissor" and player_2 == "paper":
        print("Player 1 wins the round")

    elif player_1 == "scissor" and player_2 == "rock":
        print("Player 2 wins the round")
 

game(1)
game(2)
game(3)