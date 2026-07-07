# This file is for the creation of effects. What they do happen in characters

class effects:
    def __init__(self, name, desc, alignment, stackable = True, persistant = False):
        self.name = name
        self.desc = desc
        self.alignment = alignment
        self.stackable = stackable
        self.persistant = persistant