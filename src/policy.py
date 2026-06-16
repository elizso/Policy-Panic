class Policy:
    def __init__(self, name, effects):
        self.name = name
        self.effects = effects

    def apply(self, state):
        for key, change in self.effects.items():
            setattr(state, key, getattr(state, key) + change)
