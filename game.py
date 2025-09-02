from play import Play, present_roll_of_dice
from player import Player
from utils import flush

def game(playerList:list[Player]):
    input('Press enter to begin round > ')
    for player in playerList:
        flush()
        print(f'{player.name} will now play.\n')
        input(f'Press enter to begin play for {player.name} > ')

        play = Play()

        play.run(present_roll_of_dice)

        player.append_to_score(play.get_final_score())
    

        input('Move to next > ')
    
    flush()

    print('Current Standings\n')

    leaderboard = sorted(playerList, key=lambda x: x.total_points, reverse=True)

    for index, person in enumerate(leaderboard):
        print(f" {index + 1} | {person.get_score()} pts -> {person.name}")
    
    print('\n\n')