import random

from core.concurent import Concurents
class Goblin(Concurents):
    def __init__(self,name):
        super().__init__(name)
        self.lst = ['Knife', 'sword', 'axe']
        self.weapon = random.choice(['Knife', 'sword', 'axe'])
        self.speed = random.randint(5,10)
        self.power = random.randint(5,10)
        self.armor_rating = 1
        self.hp = 20

        self.type = 'goblin'
    def speak(self):
        print(f'{self.type} {self.name} say A NOUS DEUX!!! ')
    def attack(self):
        pass
