from state import GameState
from policy import Policy
from event import Event
from data import policies
from data import events
from chaos import OppositionLeader
from minister import Minister
from data import ministers
import random

class Game:
    def __init__(self):
        self.state = GameState()
        self.policies = random.choices(policies.policies, k = 5)
        self.eventP = 0.5
        self.game_over_reason = ""
        self.event = None
        self.eventHappened = False
        self.isOver = False
        self.opposition = random.choice(policies.opposition_leaders)
        self.oppositionP = 0.75
        self.oppositionAttack = False
        self.oppositionAttackStr = ""
        self.electionNight = False
        self.electionHeadline = ""
        self.minister = None
        self.chooseMinister = True

    def take_turn(self, policyInd):
        self.eventHappened = False
        self.oppositionAttack = False
        self.electionNight = False

        if self.chooseMinister:
            return

        policy = self.policies[policyInd]
        policy.apply(self.state)
        self.policies.pop(policyInd)
        self.policies.append(random.choice(policies.policies))

        if self.minister is not None:
            self.minister.apply_yearly_effects(self.state)

        self.state.year += 1
        if self.state.year % 4 == 0:
            self.election()

        if self.is_over():
            return

        if random.random() > self.eventP:
            self.eventHappened = True
            self.event = random.choice(events.events)
            self.event.apply(self.state)
        if random.random() > self.oppositionP:
            self.oppositionAttack = True
            self.oppositionAttackStr = self.opposition.attack(self.state)

        self.opposition.support = max(20, self.opposition.support - 1)

        if self.state.gdp > 110:
            self.state.approval += 1

        if self.state.happiness > 70:
            self.state.approval += 1

        if self.state.budget > 80:
            self.state.approval += 1



    def is_over(self):
        if self.isOver:
            return self.isOver
        self.isOver = True
        if self.state.budget <= 0:
            self.game_over_reason = "Good job for bankrupting the country! You get a medal for that."
            return True
        if self.state.approval <= 0:
            self.game_over_reason = "No one likes you in this country. Even your mom hates you. "
            return True
        if self.state.gdp <= 0:
            self.game_over_reason = "The economics went down and everyone was unhappy with you. Maybe come back after you've taken ECON101."
            return True
        if self.state.inequality > 100:
            self.game_over_reason = "The inequality is insane. How did you get there? No wonder your house got set on fire. "
            return True
        if self.state.happiness <= 0:
            self.game_over_reason = "You got the rich unhappy too? That's some crazy work. I see how you got overthrown and put in jail."
            return True
        self.isOver = False
        return False

    def show_state(self):
        print ("----------REPORT-----------")
        print ("Year:", self.state.year)
        if (self.eventHappened):
            print ("Event:", self.event.headline)
            print ("Event effect")
            for effect in self.event.effects.keys():
                print("\t"+effect+": " + str(self.event.effects[effect]))
        print ("Budget:", self.state.budget)
        print ("Approval:", self.state.approval)
        print ("GDP:", self.state.gdp)
        print ("Inequality:", self.state.inequality)
        print ("Happiness:", self.state.happiness)

    def show_policies(self):
        print("-----Available Policies-----")
        for policy in self.policies:
            print ("Policy:", policy.name)

            for effect in policy.effects.keys():
                print(effect+": " + str(policy.effects[effect]))
            print("--------------------")

    def choose_minister(self, ministerInd):
        self.minister = ministers.ministers[ministerInd]
        self.chooseMinister = False

    def election(self):
        self.electionNight = True

        government_vote = (
            self.state.approval
            + self.state.happiness // 4
            + self.state.gdp // 5
            - self.state.inequality // 5
            + random.randint(-10, 10)
        )

        government_vote = min(government_vote, 100)

        opposition_vote = (
            self.opposition.support
            + random.randint(-10, 10)
        )

        opposition_vote = min(opposition_vote, 100)

        if (government_vote >= 100):
            opposition_vote = 0
        if (opposition_vote >= 100):
            government_vote = 0


        print("\n🗳️ Election night!")
        print(f"Government: {government_vote}%")
        print(f"Opposition: {opposition_vote}%")

        if opposition_vote > government_vote:
            self.electionHeadline = (
                f"Election Night: {self.opposition.name} wins "
                f"({opposition_vote}% vs {government_vote}%)"
            )

            self.game_over_reason = (
                f"The voters examined your record and decided "
                f"to try literally anyone else."
            )

            self.isOver = True
            return True
        else:
            self.electionHeadline = (
                f"Election Night: You survive "
                f"({government_vote}% vs {opposition_vote}%)"
            )
            self.isOver = False
            return False

    def apply_synergies(self, policy):
        name = policy.name.lower()

        if "carbon tax" in name or "green energy" in name:
            self.state.green_transition += 1

        if "cut welfare" in name:
            self.state.welfare_cuts += 1

            if self.state.welfare_cuts >= 2:
                self.eventHappened = True
                self.event = Event(
                    "Mass protests erupt after citizens notice your welfare policy is just 'make poor people poorer'.",
                    {"approval": -8, "happiness": -5}
                )
                self.event.apply(self.state)

        if "tax cut" in name:
            self.state.tax_cuts += 1

            if self.state.tax_cuts >= 3:
                self.eventHappened = True
                self.event = Event(
                    "Treasury confirms the budget cannot be balanced using vibes and tax cuts alone.",
                    {"budget": -10}
                )
                self.event.apply(self.state)

        if "public housing" in name or "schools" in name or "healthcare" in name:
            self.state.public_investment += 1

            if self.state.public_investment >= 3:
                self.eventHappened = True
                self.event = Event(
                    "Voters are shocked to discover public services improve when funded.",
                    {"approval": 4, "happiness": 5}
                )
                self.event.apply(self.state)

        if self.state.green_transition >= 3:
            self.state.gdp += 4
            self.state.happiness += 2

    def getBudget(self):
        return self.state.budget

    def getYear(self):
        return self.state.year

    def getApproval(self):
        return self.state.approval

    def getGDP(self):
        return self.state.gdp

    def getIneq(self):
        return self.state.inequality

    def getHappy(self):
        return self.state.happiness

    def getPolicies(self):
        return self.policies
