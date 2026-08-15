import sys
import random

def guess_number(name='playerOne'):
    game_count = 0
    player_wins = 0

    def player_guess_number():
        nonlocal name
        nonlocal player_wins

        playerchoice = input(
            f"\n{name}, guess which number I'm thinking of ...1, 2,or 3.\n\n" )
       
        if playerchoice not in ["1", "2", "3"]:
          print(f"{name}, please enter 1, 2, or 3.")
          return player_guess_number()

        computerchoice = random.choice("123")
        print(f"\n{name}, you chose {playerchoice}.")
        print(
           f"I was thinking about the number {computerchoice}.\n"
        )
        

        

        player = int(playerchoice)
        computer = int(computerchoice)

        def decide_winner(player, computer):
           nonlocal name
           nonlocal player_wins

           if player == computer:
              player_wins += 1
              return f"🍕 {name}, you win!"
           else:
              return f"Sorry, {name}, Better luck next time.🤨"

           game_result = decide_winner(player, computer)
           print(game_result)

           nonlocal game_count
           game_count += 1

           print(f"\nGame count:{game_count}")
           print(f"\n{name}'s wins: {player_wins}")
           print(f"\nYour winning percentage: {player_wins/game_count:.2%}")

           print(f"\nplay again. {name}?")

           while True:
              playagain = input("\nY for Yes or \nQ for Quit\n")
              if playagin.lower() not in ["y", "q"]:
                 continue
              else:
                 break

              if playagain.lower() == "y":
                 return player_guess_number()
              else:
                 print("\n 🍕 🍕 🍕 🍕")
                 print("Thank you for playing!\n")
                 if __name__ == "__main__":
                    sys.exist(f"Bye {name}! 🖐")
                 else:
                    return

              return player_guess_number

           if __name__ == "__main__":
              import argparse
              parser = argparse.ArgumentParser(
                 description="Provides a Personalized game experience."
              )
              parse.add_argument(
                 '-n', '--name', metvar='name',
                 required=True, help='The name of the person playing the game.'
              )

              args = parse.parse_args()
              guess_my_number = guess_number(args.name)
              guess_my_number()

