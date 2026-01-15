import random
def replay():
    return input('Do you want to play again? Enter Yes or No: ').lower().startswith('y')

comp_count = 0
human_count = 0
game_on = True

print("Welcome to Rock, Paper, Scissors!")
print("The first player to reach 5 wins the game.")

while True:
    while game_on:
        option = ['Rock', 'Paper', 'Scissor']

 
        comp_choice = random.choice(option)


        while True:
            try:

                human_input = int(input('Choose Rock(0), Paper(1), or Scissor(2): '))
            
    
                if human_input in (0, 1, 2):
                    human_choice = option[human_input]
                    break
                else:
                    print("Invalid value. Please enter 0, 1, or 2.")
            except ValueError:
                print("Invalid input. Please enter a number.")

        print(f"\nComputer chose: {comp_choice}")
        print(f"Human chose: {human_choice}\n")


        if comp_choice == human_choice:
            print('Draw')
        elif (comp_choice == 'Rock' and human_choice == 'Scissor') or \
             (comp_choice == 'Paper' and human_choice == 'Rock') or \
             (comp_choice == 'Scissor' and human_choice == 'Paper'):
                print('Computer won this round!')
                comp_count += 1
        else:
            print('Human won this round!')
            human_count += 1

        print(f"\nCurrent Score: Human {human_count} - Computer {comp_count}")

        if comp_count == 5:
            print("\n*** The Computer has won the game! ***")
            game_on = False
        elif human_count == 5:
            print("\n*** You have won the game! ***")
            game_on = False
    if not replay():
        break
print("\nThank you for playing!")
