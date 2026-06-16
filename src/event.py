class Event:
    def __init__(self, headline, effects):
        self.headline = headline
        self.effects = effects

    def apply(self, state):
        for key, change in self.effects.items():
            setattr(state, key, getattr(state, key) + change)
