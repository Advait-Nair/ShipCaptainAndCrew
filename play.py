import random
import time
from collections.abc import Callable

class Play:
    """This is an implementation of a play, for one player."""

    number_banked: int
    final_score: int


    target_order = [6,5,4] # Ship, captain and crew
    times_can_roll = 3


    max_dice_in_roll = 5
    dice_range = [1,6]



    def __init__(self):
        self.number_banked = 0
        self.final_score = 0

    def roll_dice(self) -> list[int]:
        """Roll the dice based on the provided class properties configuration."""

        # Ensure uniqueness between turns
        random.seed(time.time())

        # We minus the number banked as the player takes some dice away to crew the ship
        return [random.randint(*Play.dice_range) for _ in range(Play.max_dice_in_roll - self.number_banked)]

    
    def run(self, roll_presenter_fn:Callable[[list[int], int, int, int], None]):
        """Run the play."""
        print('\n\n')
        # Player rolls the dice up to times_can_roll times
        for roll_number in range(Play.times_can_roll):
            roll = self.roll_dice()

            game_won = False
            was_banked = False
            while Play.target_order[self.number_banked] in roll:
                was_banked = True
                # External function gets the roll list to present in the cli
                roll_presenter_fn(roll, roll.index(Play.target_order[self.number_banked]), roll_number=roll_number)

                # We've got another one (ship, captain or crew)
                roll.remove(Play.target_order[self.number_banked])
                self.number_banked += 1

                # Did we get the order within the three turns? Is the number
                # succesfully banked equal to 3, or the needed target order?
                if len(Play.target_order) == self.number_banked:
                    self.final_score = sum(roll)
                    roll_presenter_fn(roll, roll_number=roll_number, got_points=self.final_score)
                    game_won = True
                    break
            if not was_banked:
                roll_presenter_fn(roll, roll_number=roll_number)
            # print(roll, game_complete)
            if game_won: return
        
        roll_presenter_fn(['!'], got_points=0)
        


    def get_final_score(self): return self.final_score


# Driver Code

def build_ascii_art_line(art:str, length:int, pad:int = 2) -> str:
    str_result = ""
    for part_of_line in [art + ' '*pad for _ in range(length)]: str_result += part_of_line
    return str_result + '\n'

def present_roll_of_dice(nlist: list[int], point_to_index: int = -1, roll_number=1, got_points:int|None=None):
    dice_line = f"Roll {roll_number + 1}\n"
    if got_points != None: dice_line = f"{got_points} points achieved.\n"
    dice_top    = "┌─────┐"
    dice_middle = "│  x  │"
    dice_bottom = "└─────┘"
    padding = 3
    caret = '▲'
    anticaret = ' '
    sidecaret = '■'

    dice_line += build_ascii_art_line(art=dice_top, length=len(nlist), pad=padding)
    formatted_pad = dice_middle + ' '*padding
    for i, n in enumerate(nlist):
        if i == point_to_index:
            dice_line += formatted_pad.replace('  x  ', f"{sidecaret} {str(n)} {sidecaret}")
            continue
        dice_line += formatted_pad.replace('x', str(n))
    dice_line += '\n' + build_ascii_art_line(art=dice_bottom, length=len(nlist), pad=padding)

    if point_to_index >= 0:
        caret_instruments = formatted_pad.replace('│',' ') * len(nlist)
        for caret_location in range(len(nlist)):
            if caret_location == point_to_index:
                caret_instruments = caret_instruments.replace('x', caret, 1)
                continue
            else:
                caret_instruments = caret_instruments.replace('x', anticaret, 1)
        dice_line += caret_instruments + '\n'
        # insert_caret_at = formatted_pad.index('x') * point_to_index
        # dice_line += ''.join([(' ' if n_at != insert_caret_at else '▲') for n_at in range(len(formatted_pad) * point_to_index)])
        
    print(dice_line)

