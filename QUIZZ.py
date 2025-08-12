print("Welcome to the Qizz Game!")
print("Let's start the quiz!")
print("There are 6 questions in total.You can skip a question by entering 'skip'.")
input("press any key to continue")
player_name = list(input("Please enter 2 player names separated by a space  : ").split())
player_score=dict.fromkeys(player_name, 0)
current_player = player_name[0]
questions = {
    "What keyword is used to define a function in Python?": "def",
    "What data type is used to store True or False values in Python?": "bool",
    "Which symbol is used for comments in Python?": "#",
    "What method is used to add an item to the end of a list in Python?": "append",
    "What keyword is used to create a loop that iterates over a sequence in Python?": "for",
    "What is the file extension for Python files?": ".py"
}
for question, answer in questions.items():
    print(f"\n{current_player}'s turn")
    print(question)
    player_answer = input("Your answer: ").strip().lower()
    attempts = 2
    while attempts > 0:
        if player_answer == "skip":
            print(f"{current_player} skipped the question.")
            break
        elif player_answer == answer:
            print("Correct!")
            player_score[current_player] += 1
            break
        else:
            attempts -= 1
            if attempts > 0:
                player_answer = input(f"Wrong! You have {attempts} attempts left. Try again: ").strip().lower()
            else:
                print(f"Wrong! The correct answer is: {answer}")

    if player_answer == answer:
        print("Correct!")
        player_score[current_player] += 1
    else:
        print(f"Wrong! The correct answer is: {answer}")
    current_player = player_name[1] if current_player == player_name[0] else player_name[0]
print("\nQuiz Over!")
print("Final Scores:")
for player, score in player_score.items():
    print(f"{player}: {score}")

# Check for draw or winner
max_score = max(player_score.values())
winners = [player for player, score in player_score.items() if score == max_score]

if len(winners) > 1:
    print("It's a draw match!")
else:
    print(f"Congratulations {winners[0]}! You are the Quiz Champion!")


