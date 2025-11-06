

from core.player import Player
from core.orc import Orc
from core.goblin import Goblin
from core.concurent import Concurents
from game import Game

def main():
    game = Game()
    player = game.create_player()
    print(f'the player {player.name}')
    monster = game.choose_random_monster()
    print(f'the monster {monster.type}  {monster.name }')
    while game.check_win(player,monster) is True  :

        game.battle(player,monster)
        game.is_winner(player , monster)


if __name__ == '__main__':
    main()