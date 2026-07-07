# This file will handle moves, the moves list and rarities

import random
import math
from theConsole import console
rarities = {"starter":[],"common":[],"uncommon":[],"rare":[],"mystery":[]}
# Starter only appears at the start of the run, good for debug moves
# Mystery has a 1% chance of appearing

class moves:
    def __init__(self, name, desc, clasm, typey, baseDMG = tuple, hits = tuple, rarity = str, target = str, energy = int, debuff = dict, debuffChance = int, rarities = dict):
        # Name is the name, desc is a description, clasm is the class of the move, typey is what stat it is based on, hits is how many time it happens (min,max), rarity is it's rarity, target is who it affects, rarities is the rarities dictionary, energy is how much mana you need to use the move
        self.name = name
        self.desc = desc
        self.clasm = clasm
        self.typey = typey
        self.baseDMG = baseDMG
        self.hits = hits
        self.target = target
        self.energy = energy
        self.debuff = debuff
        self.debuffChance = debuffChance # lower = better
        rarities[rarity].append(self)

    def useMove(self, listOfEnemies, target, user):
        console.print(f"{user.name} is using {self.name}")
        if self.typey == "magic":
            dmgBoost = (math.ceil(user.magic/2),math.floor(user.magic*1.5))
        elif self.typey == "physical":
            dmgBoost = (math.ceil(user.physical/2),math.floor(user.physical*1.5))
        elif self.typey == "both":
            combined = user.magic+user.physical
            dmgBoost = (math.ceil(combined/2),math.floor(combined*1.5))
        elif self.typey == "average":
            combined = (user.magic+user.physical)/2
            dmgBoost = (math.ceil(combined/2),math.floor(combined*1.5))
        elif self.typey == None:
            dmgBoost = (0,0)

        if self.clasm == "attack":
            if self.target == "all":
                console.print(f"{user.name} is attacking everyone!")
                totDMG = 0
                for enemy in listOfEnemies:
                    dmgDealt = 0
                    hits = random.randint(self.hits)
                    for hits in range(hits):
                        damage = random.randint(self.baseDMG) + random.randint(dmgBoost)
                        enemy.takeDamage(damage)
                        dmgDealt += damage
                    if hits == 1:
                        console.print(f"{enemy.name} took {dmgDealt} damage!")
                    else:
                        console.print(f"{enemy.name} took a total of {dmgDealt} damge!")
                    totDMG += dmgDealt
                console.print(f"{user.name} dealt a total of {totDMG} damage!")
            elif self.target == "random":
                console.print(f"{user.name} is attacking randomly!")
                totDMG = 0
                for hits in range(hits):
                    enemy = listOfEnemies[random.randint(0, len(listOfEnemies)-1)]
                    damage = random.randint(self.baseDMG) + random.randint(dmgBoost)
                    enemy.takeDamage(damage)
                    totDMG += damage
                    if self.debuffChance != 0:
                        if random.randint(1,self.debuffChance) == self.debuffChance:
                            self.debuff{debuff:amount}
                console.print(f"{user.name} dealt a total of {totDMG} damage!")
            elif self.target == "single":
                enemy = listOfEnemies[target]
                for hits in range(hits):
                    damage = random.randint(self.baseDMG) + random.randint(dmgBoost)
                    enemy.takeDamage(damage)
                    totDMG += damage
                console.print(f"{enemy.name} took a total of {totDMG} damage!")