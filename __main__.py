from game import game
from player import Player, getPlayerEntries, modifyPlayerEntries
from utils import flush

if __name__ == '__main__':
    flush()
    print('_-_-_-_ A Ship, Its Crew and the Captain _-_-_-_')
    input('\n\nBegin [Enter] > ')
    flush()
    players_playing = modifyPlayerEntries(is_addition=False)

    continue_game = True

    while continue_game:
        game(players_playing)

        while True:
            choice = input('Do you want to:\ncontinue game [press ENTER without input]\nmodify players [type players]\nquit [type quit]\n\n > ').strip().lower()

            match choice:
                case 'players':
                    flush()
                    players_playing = modifyPlayerEntries(players_playing, is_addition=True)
                    input('\n\nStart next round > ')
                    break
                case 'quit':
                    print('\n\nExiting...\n\n')
                    exit(1)
                case '':
                    flush()
                    break
        