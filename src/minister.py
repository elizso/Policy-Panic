class Minister:
    def __init__(self, name, role, description, yearly_effects):
        self.name = name
        self.role = role
        self.description = description
        self.yearly_effects = yearly_effects

    def apply_yearly_effects(self, state):
        for key, change in self.yearly_effects.items():
            setattr(state, key, getattr(state, key) + change)

     
