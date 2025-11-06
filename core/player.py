import random

from core.concurent import Concurents
class Player(Concurents):
    def __init__(self,name,profession):
        super().__init__(name)
        self.profession = profession
        self.speed = random.randint(5, 10)
        self.hp = 50
        self.armor_rating = random.randint(5,15)
        if self.profession == 'doctor':
            self.hp = 50 + 10
        if self.profession == 'warrior':
             self.power = random.randint(5, 10)
        else :
            self.power = random.randint(5, 10)+2
    def speak(self):
        print(f'{self.name} say A NOUS DEUX!!! ')
    def attack(self):
        pass
