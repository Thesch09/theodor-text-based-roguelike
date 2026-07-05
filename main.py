# In here the main game loop will be handled

import random
from theConsole import console

listOfEnemies = []

runs = 0
wins = 0
loss = 0

running = True
gameState = "start" # possible states: start, combat, event, shop, rest

while running:
    if gameState == "start":
        console.print("test")
        running = False