from state import GameState
import random

class OppositionLeader:
    def __init__(self, name, style, populism, competence):
        self.name = name
        self.style = style
        self.populism = populism
        self.competence = competence
        self.support = 35

    def attack(self, state):
        damage = self.populism // 2 + random.randint(-2, 2)

        if state.approval < 35:
            damage += 1

        state.approval -= damage
        self.support += max(1, damage // 3)

        return (f"🗣️ {self.name} attacks the government. Approval -{damage}")
