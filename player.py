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

class player(character):
    def __init__(self):
        self.health = self.maxHealth
        self.mana = self.maxMana
        self.effects = {}
        self.block = 0
        self.level = 1
        self.xp = 0
        self.xpToLevel = 10 * self.levelUpMult # might add difficulty mult
    
    def takeDamage(self, damage):
        #initDamage = damage
        if damage - self.block == damage:
            console.print(f"{self.name} is taking {damage} unblocked damage!")
            self.health -= damage
        elif damage - self.block == 0:
            console.print(f"{self.name} had just enough block to not take {damage} damage!")
            self.block = 0
        elif damage - self.block < 0:
            console.print(f"{self.name} blocked {damage} damage")
            self.block -= damage

    def getEffect(self, effect, amount):
        if effect.stackable == False:
            self.effects.update({effect:True})
            if effect.alignment == "positive":
                console.print(f"{self.name} gained {effect.name}!")
            elif effect.alignment == "neutral":
                console.print(f"{self.name} got {effect.name}!")
            elif effect.alignment == "wevil":
                console.print(f"{self.name} was inflicted with {effect.name}!")
            return

        elif effect in self.effects:
            amount += self.effects.get(effect)
        self.effects.update({effect:amount})
        if effect.alignment == "positive":
            console.print(f"{self.name} gained {amount} {effect.name}!")
        elif effect.alignment == "neutral":
            console.print(f"{self.name} got {amount} {effect.name}!")
        elif effect.alignment == "wevil":
            console.print(f"{self.name} was inflicted with {amount} {effect.name}!")

    def effectTick(self):
        removals = []
        for effect in self.effects:
            if effect.stackable != False:
                currentAmount = self.effects.get(effect)
                if currentAmount - 1 != 0:
                    self.effects.update({effect:currentAmount-1})
                else:
                    removals.append(effect)
        for effect in removals:
            self.effects.pop(effect)
            console.print(f"{self.name} no longer has {effect.name}!")

    def draftMove(self, rarities):
        console.print(f"{self.name} is getting a new move!")
        console.print("debug")
        ## CONTINUE AFTER MOVES HAVE BEEN MADE ##

    def levelUp(self, rarities):
        console.print(f"{self.name} leveled up to level {self.level}!")
        self.xp -= self.xpToLevel
        self.level += 1
        self.xpToLevel *= (self.levelUpMult + self.level)

        asking = True
        while asking:
            console.print("")
            console.print("What do you do?")
            console.print("1. Health up\n2. Mana up\n3. Gain a new move")
            selection = input("")

            if selection.lower().strip() in ["1", "health"]:
                console.print(f"{self.name} got healthier!")
                plusStat = random.randint(math.ceil(self.level/2), self.level*2) + self.physical
                console.print(f"+{plusStat} HP")
                asking = False
            elif selection.lower().strip() in ["2", "mana"]:
                console.print(f"{self.name} got smarter!")
                plusStat = random.randint(math.ceil(self.level/2), self.level*2) + self.magic
                console.print(f"+{plusStat} Mana")
                asking = False
            elif selection.lower().strip() in ["3", "move", "attack"]:
                self.draftMove(rarities)
                asking = False
        self.mana = self.maxMana
        self.health = self.maxHealth
        