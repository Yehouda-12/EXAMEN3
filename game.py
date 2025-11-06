from core.concurent import Concurents
from core.player import Player
from core.goblin import Goblin
from core.orc import Orc
import random


class Game:
    def start(self):
        A = self.show_menu()
        if  A == 1:
            return True

        else :
            return False




    def show_menu(self):
        a = input('1. Fight\n'
                  '2. Exit ')
        return a


    def create_player(self):
        player = Player('YEHOUDA','doctor')
        return player
    def choose_random_monster(self):
        monster = random.choice([Goblin('Dobby'),Orc('Grok')])
        return monster
    def battle(self,player ,monster):




            dice1 = self.roll_dices(6)
            print('The player roll dice :',dice1)
            dice2 = self.roll_dices(6)
            print('The monster  roll dice :', dice2)
            player.speed += dice1
            monster.speed += dice2
            if player.speed > monster.speed:
                print('the player attack')
                attacker = player
                is_attacked = monster
                dice3= self.roll_dices(20)
                attacker.speed += dice3
                if attacker.speed > is_attacked.armor_rating:
                    dice4 = self.roll_dices(6)
                    damage = dice4 + attacker.power
                    is_attacked.hp -= damage
                    print('the player make damage')
                else :
                    is_attacked = player
                    attacker = monster
            elif monster.speed > player.speed:
                print('the monster attack')
                attacker = monster
                is_attacked = player
                dice3 = self.roll_dices(20)
                attacker.speed += dice3
                if attacker.speed > is_attacked.armor_rating:
                    print(f'the monster make damage with {monster.weapon}')
                    dice4 = self.roll_dices(6)
                    damage = dice4 + is_attacked.power
                    if attacker.weapon == 'knife':
                        is_attacked.hp -= damage * 0.5
                    elif attacker.weapon == "sword":
                        is_attacked.hp -= damage
                    else :
                        is_attacked.hp -= damage * 1.5
                else:
                    attacker = player
                    is_attacked = monster

            else :
                attacker = player
                is_attacked = monster



    def roll_dices(self,sides):
        return random.randint(1,sides)

    def check_win(self,player,monster):
        if player.hp <= 0:
            return False
        elif monster.hp <=0:
            return False
        else:
            return True

    def is_winner(self,player,monster):
        if player.hp > 0 and monster.hp <=0:
            print(f'the winner is {player.name}')
        elif monster.hp > 0 and player.hp <=0:
            print(f'the winner is {monster.name}')
        else:
            return None

    def diplay(self,player,menu):
        pass
