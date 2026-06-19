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
        damage = self.populism // 3 + random.randint(-1, 1)

        if state.approval > 60:
            damage = 0

        if state.approval < 35:
            damage += 1

        state.approval -= damage
        self.support += 1

        return (f"🗣️ {self.name} attacks the government. Approval -{damage}")
