# In here the player and playble characters will be handled

import random
import time
import math
from theConsole import console

class character:
    def __init__(self, name, desc, maxHealth, physical, maxMana, magic, levelUpMult, inventory = None):
        self.name = name # name of character, duh
        self.desc = desc # description of character, duh
        self.maxHealth = maxHealth # maximum health of character, duh
        self.physical = physical # the physical ability of the character, influences health up and damage
        self.maxMana = maxMana # the maximum mana of character, duh
        self.magic = magic # the magical ability of the character, influences mana up and magic damage
        self.levelUpMult = levelUpMult # How much more expensive a level up becomes
        self.inventory = inventory # the starting inventory of character, duh

class player:
    def __init__(self, name, desc, maxHealth, physical, maxMana, magic, levelUpMult, inventory = None):
        self.name = name # name of character, duh
        self.desc = desc # description of character, duh
        self.maxHealth = maxHealth # maximum health of character, duh
        self.physical = physical # the physical ability of the character, influences health up and damage
        self.maxMana = maxMana # the maximum mana of character, duh
        self.magic = magic # the magical ability of the character, influences mana up and magic damage
        self.levelUpMult = levelUpMult # How much more expensive a level up becomes
        self.inventory = inventory # the starting inventory of character, duh
        self.level = 1
        self.xp = 0
        self.xpToLevel = 10 * self.levelUpMult # might add difficulty mult
    
    def draftMove(self, moveList, rarities):
        console.print(f"{self.name} is getting a new move!")
        console.print("debug")
        ## CONTINUE AFTER MOVES HAVE BEEN MADE ##

    def levelUp(self, moveList, rarities):
        console.print(f"{self.name} leveled up to level {self.level}!")
        self.xp -= self.xpToLevel
        self.level += 1
        self.xpToLevel *= (self.levelUpMult + self.level)

        console.print("")
        console.print("What do you do?")
        console.print("1. Health up\n2. Mana up\n3. Gain a new move")
        selection = input("")

        if selection.lower().strip() in ["1", "health"]:
            console.print(f"{self.name} got healthier!")
            plusStat = random.randint(math.ceil(self.level/2), self.level*2) + self.physical
            console.print(f"+{plusStat} HP")
        elif selection.lower().strip() in ["2", "mana"]:
            console.print(f"{self.name} got smarter!")
            plusStat = random.randint(math.ceil(self.level/2), self.level*2) + self.magic
            console.print(f"+{plusStat} Mana")
        elif selection.lower().strip() in ["3", "move", "attack"]:
            self.draftMove(moveList, rarities)