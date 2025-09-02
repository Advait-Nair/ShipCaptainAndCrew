

from utils import flush


class Player:
    name: str
    total_points: int = 0

    def __init__(self, name):
        self.name = name
    
    def append_to_score(self, add_score): self.total_points += add_score

    def set_score(self, new_score): self.total_points = new_score

    def get_score(self) -> int: return self.total_points

    def __str__(self):
        return self.name


def show_players(playerList:list[Player], title='Players'):
    print(f'\n\n\n{title}\n\n','\n'.join(map(lambda p: ' -> ' + p.__str__(), playerList)), '\n', sep='')

def is_playing(name:str, playerList:list[Player]):
    return name in map(lambda p: p.name, playerList)

def getPlayerEntries(min_players = 2, logic_fn=None, is_addition=False, existing_plist=[], dont_show_list=False) -> list[Player]:
    playerList = existing_plist

    player_ask_loop = True
    while player_ask_loop:
        if len(playerList) != 0:
            flush()
            show_players(playerList)
        else: flush()
        raw = input('Player Name to Add/Remove [type \'play\' to play] > ')
        name = raw.strip()


        if name.lower() == 'play':
            if len(playerList) < min_players:
                print(f'\nThere must be at least {min_players} to continue!')
                input('Got it! > ')
                continue

            if dont_show_list: return playerList
            if is_addition: show_players(playerList, title='New Players')
            else: show_players(playerList)
            return playerList
        


        if len(name) == 0: continue

        # If the logic function exists and returns false, do not add name
        if logic_fn:
            if not logic_fn(name, playerList): continue

        if is_playing(name, playerList):
            print('Player already exists!')
            continue

        playerList.append(Player(
            name=name
        ))


def modifyPlayerEntries(players_playing: list[Player] = [], is_addition=True) -> list[Player]:
    print('-- Player Configuration -- \n\nType a new player name to add a player. Type an existing name to remove the player.\n')
    input('\nUnderstood [Enter] > ')
    def removal_logic(name:str, plist:list[Player]):
        if is_playing(name, plist):
            confirm = input(f'\nRemove {name}? [type yes, else aborts] > ').strip().lower()
            if confirm == 'yes':
                for i, p in enumerate(plist):
                    if p.name == name:
                        plist.pop(i)
        
            return False
        return True
    
    new_players = getPlayerEntries(min_players=2, dont_show_list=not is_addition, logic_fn=removal_logic, is_addition=is_addition, existing_plist=players_playing)
    flush()
    show_players(new_players)

    return new_players