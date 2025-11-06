import random

from core.concurent import Concurents
class Orc(Concurents):
    def __init__(self,name):
        super().__init__(name)
        self.weapon = random.choice(['Knife', 'sword', 'axe'])
        self.hp = 50
        self.speed = random.randint(0,5)
        self.power = random.randint(10,15)
        self.armor_rating = random.randint(2,8)
        self.type = 'orc'
    def speak(self):
        print(f'{self.type} {self.name} say A NOUS DEUX!!! ')
    def attack(self):
        pass